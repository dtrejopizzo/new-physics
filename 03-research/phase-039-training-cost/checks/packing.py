"""Directional packing of stationary calibration devices. Exact arithmetic."""
from hashlib import sha256
from pathlib import Path
from runpy import run_path
from fractions import Fraction as F
from math import factorial, isqrt


def check(ok):
    if not ok:
        raise ArithmeticError('sharp comparison')


def low(x):
    return F(isqrt(int(x*10**32)),10**16)


def high(x):
    return low(x)+F("1e-16")


def tail(x):
    # x≥0. Upper Taylor polynomial on exp(-x²u²/2).
    check(x>=0)
    c=F(".797886")
    check(c*c*F("3.14159")>2)
    area=x*sum((-x*x/2)**i/((2*i+1)*factorial(i)) for i in range(17))
    check(1>c*area)
    return (1-c*area)/2


def sharp(n,s,t,c=".0185",y=".753",k=6,pair=False):
    s,t,c=map(F,(s,t,c))
    check(4*t*t<s and t>0 and c>0 and n>0)
    m=0 if pair else t
    r=t/(low(s)-m)
    d=4*t*t
    check(0<r<F('.1'))
    L=s/(d*(1+r))-3
    check(L>1)
    b=0 if pair else F(1,3)
    A=1 if pair else 1+1/(4*b*L)
    h=d*A
    end=c+n*h
    a,u=low(c),high(end)
    check(a>0)
    I1=h/a+2*(u-a)
    I3=h/a**3+2*(1/a-1/u)
    pi0,ex0=F("3.14159"),F("2.71828")
    check(2*pi0*ex0**2*F(".294")**2>4)
    check(2*pi0*ex0**3*F(".179")**2>4)
    space=(F(".294")*A/(36*(1-b)*L)+F(".179")*r*r/12)*I3/(1-r*r)**2
    time=F(".1")*h*(I1+I3)
    y=0 if pair else F(y)
    check(0<=y<=1 and k>=1)
    el=sum(y**i/F(factorial(i)) for i in range(12))
    eu=el+2*y**12/F(factorial(12))
    g=el*tail(u+y/low(end))+tail(u-y/u)/eu
    threshold=F(".10") if pair else F(".05")*(1/el+eu/k)
    return g-space-time,threshold


def test(label,w,J,tag,s,t,c,n):
    w,J,s,t,c,e=map(F,(w,J,s,t,c,'.00005'))
    tau=e+s
    gap=F('.08')*F(['.6337','.63388','.999'][tag])-tau*F(['2.27','2.02','2'][tag])
    sd=tau+(F('.04') if tag==2 else F('.08')*high(((1-w)*F('.32')**2+(1+w)*F('.011')**2)/F('.995')))
    check(gap>0 and J>0)
    sigma=low(gap**2/J-sd**2)
    check(2*t*sigma>e*(1+s))
    pair=(label=='raw-TX')
    check((t if pair else 2*t)+s<F('.0005'))
    B,T=sharp(n,s,t,c,".28",2,pair)
    print(label,'excludes',n,'sigma x 1e9 >=',int(sigma*10**9),
          'B x 1e12 >=',int(B*10**12),'threshold x 1e12 <=',1+int(T*10**12))
    check(B>T)


def source(name, digest):
    base = Path(__file__).resolve().parent
    path = base / Path(name).name
    if not path.is_file():
        path = base.parent.parent / name
    check(sha256(path.read_bytes()).hexdigest() == digest)
    return path


def positive(A):
    check(A==list(map(list,zip(*A))))
    while A:
        x=A[0][0]
        check(x>0)
        A=[[a-r[0]*w/x for a,w in zip(r[1:],A[0][1:])] for r in A[1:]]


def block(v):
    # Real representation, upper complex entries x+iy, z+it, h+ik.
    a,b,c,x,y,z,t,h,k=v
    r=[[a,x,z],[x,b,h],[z,h,c]]
    s=[[0,y,t],[-y,0,k],[-t,-k,0]]
    return [u+[-i for i in w] for u,w in zip(r,s)]+[w+u for u,w in zip(r,s)]


def mul(A,B):
    return [[sum(a*b for a,b in zip(x,y)) for y in zip(*B)] for x in A]


m=list(map(F,"-.003502086563 .001535671497 -.000762402883 .000565366573".split()))
G=block([1,1,1,0,0,*m])
K=block(list(map(F,".356 .020 .0283 .0005 .00228 .00019 .00141 -.00015 -.00027".split())))
positive(K)
KGK=mul(mul(K,G),K)
check(sum(z[i] for i,z in enumerate(mul(K,G)[:3]))+F("1e-9")<F(".405"))
weights=list(map(F,".88 .06 .06".split()))
L=[[F(i,1000) for i in row] for row in [[3,8,0,6,77,-57,1000,0],
                                        [-5,-2,-9,8,55,76,0,1000]]]
r3=F(".866025403784")
check(r3*r3<F(3,4)<(r3+F("1e-12"))**2)
dirs=[(1,0),(r3,F(".5")),(F(".5"),r3),(0,1),(-F(".5"),r3),(-r3,F(".5"))]


def forms(row):
    w,b,x,y,c,h,k,z,t=row
    return [w,w+b,w+c,x/2,-y/2,h/2+w*m[0],-k/2+w*m[1],
            z/2+w*m[2],-t/2+w*m[3]]


def moments(raw):
    cols=[[0]*9 for _ in range(5)]
    for row in raw:
        p=row[0]+weights[1]*(row[1]+row[4])
        check(p>0)
        a,b=[round(sum(x*y for x,y in zip(v,row[1:]))/p,10) for v in L]
        check(a*a+b*b<49)
        for k,h in enumerate((a,b,a*a,2*a*b,b*b)):
            for j,x in enumerate(row):
                cols[k][j]+=h*x
    return [forms(row) for row in cols]


def direction(i,x,y,cols):
    a,b,c,d,g=cols
    C=[x*u+y*v for u,v in zip(a,b)]
    B=block([x*x*u+x*y*v+y*y*z for u,v,z in zip(c,d,g)])
    # Guard operator order in packet coordinates.
    w=weights*2
    positive([[z-B[j][k]*w[j]*w[k]-F(".00001")*int(j==k)
               for k,z in enumerate(row)] for j,row in enumerate(KGK)])
    a,b,c,r,s,h,k,u,v=[abs(t)+F(".000002") for t in C]
    var=(weights[0]*(a*a+r*r+s*s+h*h+k*k)+weights[1]*(b*b+r*r+s*s+u*u+v*v)
         +weights[2]*(c*c+h*h+k*k+u*u+v*v))/F(".995")
    check(var<F(".03")**2)
    z=[x*a+y*b for a,b in zip(*L)]
    check(sum(map(abs,z))<2)
    c=sum(abs(z[j]) for j in (1,2,4,5,6,7))
    a=abs(z[0]+z[3])+F(".01")*c
    fro=a*a+z[0]**2+z[3]**2+2*sum(z[j]**2 for j in (1,2,4,5,6,7))
    check(F(8,3)*F("1.005")**2*fro<F("2.36")**2-F("1e-8"))
    return z,int(var*10**9)+1


def band(sp,cols):
    Q,pi,cis=sp["Q"],sp["PI"],sp["cis"]
    rows=[]
    for i in range(4096):
        u=Q//20+(2*i+1)*Q//4096
        a,b=2*pi*u//Q,32*isqrt(u*Q)
        env=cis(pi*(u-21*Q//20)//(2*Q))[0]
        terms=[]
        for angle,z in zip([a,-b,-a-b],[(0,0),m[:2],m[2:]]):
            xx,yy=cis(angle)
            terms.extend([2*env**2*(xx-int(Q*z[0])),2*env**2*(-yy+int(Q*z[1]))])
        rows.append(terms)
    err=F(40000,24*2048**2)+F("1e-9")
    for j,(x,y) in enumerate(dirs):
        h,v=direction(j,x,y,cols)
        coeff=[h[k] for k in (1,2,4,5,6,7)]
        a=[int(t*10**15) for t in coeff]
        selected=[z for z in rows if sum(i*k for i,k in zip(a,z))>0]
        u=[F(2*sum(t),4096*Q**3) for t in zip(*selected)]
        lower=sum(i*z-err*abs(i) for i,z in zip(coeff,u))-F("1e-9")
        print("angle",30*j,"cells",len(selected),"contrast lower x 1e9",int(lower*10**9),
              "C2 upper x 1e9",v)
        check(lower>F(".6372"))
        limits=list(map(F,[".021",".021",".32"]))
        for k,cap in enumerate(limits):
            check(sum((abs(q)+err)**2 for q in u[2*k:2*k+2])<4*cap**2)
    check((F(".12")*F(".32")**2+F("1.88")*F(".021")**2)/F(".995")<F(".12")**2)


def main():
    tb=run_path(str(source("phase-035-alphabet/checks/table.py",
        "5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")))
    sp=run_path(str(source("phase-035-alphabet/checks/spectra.py",
        "c1c4927f3943fab8715fc0ac09d34f55b1351b0a7a0c16b48d26a0ecafb46981")))
    raw,_=tb["setup"]()
    check(len(raw)==8626)
    band(sp,moments(raw))
    s,t,e=map(F,[".0000439",".000206",".00005"])
    tau=F(".00055")
    check(2*t+2*s<F(".0005"))
    check((7*F("1.12")+2)*F("2.3e-9")+F("2e-10")<F("1e-7"))
    g=F(".08")*F(".6372")-F("2.36")*tau-2*F("1e-7")-F(".03")*(F(".08")*F(".12")+tau)
    check(2*t*g>e*(1+2*s)*F(".405"))
    n=23600000
    B,T=sharp(n,s,t)
    print("hexagon gap x 1e12",int(g*10**12),"drift x 1e9",int((2*t+2*s)*10**9))
    print("hexagon excludes",n,"B x 1e12 >=",int(B*10**12),
          "threshold x 1e12 <=",1+int(T*10**12))
    check(B>T)
    test('raw-EP','.88','.162494199',0,'.000078','.00020048','.0085',20000000)
    test('eight-EP','.88','.155587195',0,'.000078','.00019615','.008',20900000)
    test('raw-TX','.01','.951586683',2,'.00009','.00035170','.0105',5400000)
    test('table-EP','.97','.076573834',1,'.00006','.00013708','.006',42900000)
    test('table-TX','.75','.158765819',2,'.000064','.00012760','.005',49500000)
    print("PASS")


if __name__=="__main__":
    main()
