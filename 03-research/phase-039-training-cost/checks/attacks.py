"""Finite calibration lower controls. No training draws or fitted data."""
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt, factorial
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("calibration attack check failed")


def module(name, digest):
    base=Path(__file__).resolve().parent
    path=base/name
    if not path.is_file():
        path=base.parent.parent/"phase-035-alphabet"/"checks"/name
    check(sha256(path.read_bytes()).hexdigest()==digest)
    return run_path(str(path))


def affinity(z,n):
    x=2*n*(z+z*z/(2*(1-z)))
    lo=sum((-x)**i/factorial(i) for i in range(18))
    check(0<z<1 and lo>F('.19'))
    print("excluded launches",n,"affinity squared floor x 1e12",int(lo*10**12))


def spectral(sp):
    # Use a fixed 128-bin sign mask and 32 midpoint nodes per bin.
    Q=sp["Q"]
    pi=sp["PI"]
    cis=sp["cis"]
    def phase(u):
        return cis(2*pi*u//Q+32*isqrt(u*Q))[0]
    mask=[int(phase(Q//20+(2*i+1)*Q//128)>0) for i in range(128)]
    s=0
    for i in range(4096):
        if mask[i//32]:
            u=Q//20+(2*i+1)*Q//4096
            amp=cis(pi*(u-21*Q//20)//(2*Q))[0]
            s+=2*amp**2*(phase(u)+762402883*Q//10**12)
    val=F(2*s,4096*Q**3)
    err=F(2*20000,24*2048**2)+F("1e-9")
    print("energy mask","".join(map(str,mask)))
    print("ideal TX lower floor x 1e9",int((val-err)*10**9))
    check(val-err>F(".633"))
    return val-err


def rotation(sp,raw):
    # Compare time on gT and the orthogonalized gX in a different pair.
    Q=sp["Q"]
    waves=sp["fourier"](False)
    vec=[0]*3
    for k in [0,2,4]:
        for j,p in enumerate(sp["form"](waves[k])[:3]):
            vec[j]+=sum(F(v,(i+1)*Q**2) for i,v in enumerate(p) if i%2==0)
    print("time diagonals x 1e12",*[int(v*10**12) for v in vec])
    check(vec[1]>F(".9993311") and vec[2]<F(".0002569"))
    spatial=sp["fourier"](True)
    pos=[0]*3
    for k in range(2,16,2):
        for j,p in enumerate(sp["form"](spatial[k])[:3]):
            pos[j]+=sum(F(v,(i+1)*Q**2) for i,v in enumerate(p) if i%2==0)
    width=sp["KH"]-sp["KL"]
    print("position diagonal estimates x 1e12",*[int(v*2*Q*10**12/width) for v in pos])
    check(pos[1]*2*Q/(width-2)<F(".000311"))
    check(pos[2]*2*Q/(width+2)>F(".99979"))
    check(F(".01484")**2>F(".00022") and
          (F(".01484")+F(".005"))**2<F(".0004")*(1-F(".004")**2-F(".001")**2))
    check(1-F(".0004")-F(".00032")>F(".99888"))
    r=raw[-1]
    print("rejection x 1e12",*[int(v*10**12) for v in r])
    for x,y in zip(r,".0000281297 .618771429 .0000258315 -.0000103596 .563597596 -.0000124882 -.000176481 -.005445834 -.001278521".split()):
        check(abs(x-F(y))<F("1e-9"))
    a,b,c=map(F,[".000028",".0557",".000625"])
    h,p,q=map(F,[".000015",".00009",".003464"])
    check(b>h*h/a and (c-p*p/a)*(b-h*h/a)>(q+p*h/a)**2)
    check(F(".01604")**2>F(".000257"))
    check((F(".01604")+F(".005"))**2<F(".000445")*(1-F(".004")**2-F(".001")**2))
    theta=F(".0006258")
    z=2*F(".437")*theta**2
    check(2*z<F(".001")**2)
    check((2*theta-(2*theta)**3/6)*F(".99888")>F(".00125"))
    affinity(z,2425977)


# Packet Hermitian matrices are stored as diagonal, then three upper entries.
def form(row,m):
    w,b,x,y,c,h,k,z,t=row
    return [w,w+b,w+c,x/2,-y/2,h/2+w*m[0],-k/2+w*m[1],
            z/2+w*m[2],-t/2+w*m[3]]


def positive(row):
    a,b,c,x,y,u,v,s,t=row
    ab=a*b-x*x-y*y
    return min(a,ab,c*ab+2*((x*s-y*t)*u+(x*t+y*s)*v)
               -a*(s*s+t*t)-b*(u*u+v*v))>0


def tilt(raw,m):
    # h depends only on the fixed synthetic nominal matrix, quantized at 1e-10.
    weights=list(map(F,".77 .115 .115".split()))
    cols=[[0]*9 for _ in range(2)]
    norm=0
    for row in raw:
        p=row[0]+weights[1]*row[1]+weights[2]*row[4]
        check(p>0)
        h=F(round(10**10*row[7]/p),10**10)
        norm=max(norm,abs(h))
        for col,d in zip(cols,(h,h*h)):
            for i,v in enumerate(row):
                col[i]+=d*v
    print("maximum tilt x 1e10",int(norm*10**10))
    check(norm<F("4.4"))
    C,B=[form(c,m) for c in cols]
    for name,row in zip("CB",[C,B]):
        print(name,"x 1e12",*[round(x*10**12) for x in row])
    G=[1,1,1,0,0,*m]
    check(positive([F(".1885")*g-b for g,b in zip(G,B)]))
    err=F(".000005")
    a,b,c,x,y,u,v,s,t=[abs(e)+err for e in C]
    moment=(weights[0]*(a*a+x*x+y*y+u*u+v*v)
           +weights[1]*(b*b+x*x+y*y+s*s+t*t)
           +weights[2]*(c*c+u*u+v*v+s*s+t*t))/F(".995")
    print("second moment upper x 1e9",1+int(moment*10**9))
    check(moment<F(".053")**2)
    check((F("4.4")*F("1.23")+1)*F("2.2e-9")+F("5e-11")<F("1e-7"))
    check(3*err+F(".1885")*F("1e-10")<F(".0005")*F(".995"))
    e,t,b=map(F,[".00005",".000518",".189"])
    v=t*t*b
    check(v<F(".0005")**2)
    d=e+2*v
    gap=F(".08")*F(".633")-F("2.02")*d-2*F("1e-7")-F(".053")*(F(".04")+d)
    print("slope floor x 1e9",int(gap*10**9))
    check(2*t*gap>e*(1+v))
    affinity(2*v,8180000)


def main():
    tb=module("table.py","5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")
    sp=module("spectra.py","c1c4927f3943fab8715fc0ac09d34f55b1351b0a7a0c16b48d26a0ecafb46981")
    raw,m=tb["setup"]()
    check(len(raw)==8626 and all(len(x)==9 for x in raw))
    for x,y in zip(m,"-.003502086563 .001535671497 -.000762402883 .000565366573".split()):
        check(abs(x-F(y))<F("1e-12"))
    R=sum(abs(row[7]) for row in raw)/2
    check(R+F("1.1e-9")<F(".149"))
    print("raw TX half norm floor x 1e12",int(R*10**12))
    spectral(sp)
    tilt(raw,m)
    rotation(sp,raw)
    print("PASS")


if __name__=="__main__":
    main()
