"""A coherent two-contrast dilation using FCH1 from the reviewed packing check."""
from fractions import Fraction as F
from runpy import run_path
from pathlib import Path
from hashlib import sha256
from math import isqrt


def check(ok):
    if not ok:
        raise ArithmeticError("coherent tilt")


def source(name,digest):
    base=Path(__file__).resolve().parent
    path=base / Path(name).name
    if not path.is_file():
        path=base.parent.parent / name
    check(sha256(path.read_bytes()).hexdigest()==digest)
    return path


pack=run_path(str(source("phase-039-training-cost/checks/packing.py","045bb8ead41dd3c8a726b6d19bd4fd48b595d3cc513b8a35219289ba2a183ddd")))
sharp,positive,block,mul,forms,dirs,m,G=[pack[k] for k in ("sharp","positive","block","mul","forms","dirs","m","G")]
W=list(map(F,".9134653 .0051619 .0812338 .0242742 .0634338 -.0016775 .0465193 .0026639 -.0014329".split()))
D=block(W)
positive(D)
a,b,c,x,y,f,g,j,h=W
tr=a+b+c+2*sum(z*r for z,r in zip(m,[f,g,j,h]))
check(1+F("1e-10")<tr<F("1.00001")-F("1e-10"))
d=[tr,b,x,-y,c,f,-g,j,-h]
L=[list(map(F,row.split())) for row in [".0064 .0079 -.0087 .0026 .0831 -.0613 1 -.0001","-.0034 -.0123 -.0072 .0062 .0611 .0805 -.0001 1"]]


def moments(raw):
    cols=[[0]*9 for _ in range(5)]
    for row in raw:
        p=sum(x*y for x,y in zip(d,row))/tr
        check(p>0)
        a,b=[round(sum(x*y for x,y in zip(v,row[1:]))/p,10) for v in L]
        check(a*a+b*b<49)
        for k,h in enumerate((a,b,a*a,2*a*b,b*b)):
            for j,z in enumerate(row):
                cols[k][j]+=h*z
    return [[round(x,12) for x in forms(r)] for r in cols]


def bd(A,g,sgn=1):
    positive([[g*v-sgn*z-F(".00002")*(i==j) for i,(v,z) in enumerate(zip(r,t))]
              for j,(r,t) in enumerate(zip(G,A))])


def state(r,s,cap):
    # Bound norms on the original f column by r and on both other columns by s.
    R=[F(r),F(s),F(s)]
    check(sum(abs(x) for x in d)<F("1.26"))
    B=[[F(t) for t in row] for row in [[".914",".069",".047"],
                                       [".069",".0052",".0031"],
                                       [".047",".0031",".0813"]]]
    for i in range(3):
        for j in range(3):
            check(D[i][j]**2+D[i][j+3]**2<B[i][j]**2)
    check(sum(R[i]*R[j]*B[i][j] for i in range(3) for j in range(3))
          <F(".995")*F(cap)**2)


def direction(i,x,y,cols):
    a,b,c,d,g=cols
    C=block([x*u+y*v for u,v in zip(a,b)])
    B=block([x*x*u+x*y*v+y*y*z for u,v,z in zip(c,d,g)])
    bd(B,F(".398")**2)
    bd([[v-q/F("1.005") for v,q in zip(r,t)] for r,t in zip(B,mul(C,C))],F(".3958")**2)
    for sgn in [-1,1]:
        bd(C,F(".08"),sgn)
    for j,bound in enumerate([".0007",".079",".079"]):
        check(sum((abs(r[j])+F(".000002"))**2 for r in C)<F(bound)**2)
    z=[x*a+y*b for a,b in zip(*L)]
    check(sum(map(abs,z))<2)
    a,x,y,b,s,t,h,k=z
    u=-a-b-2*sum(r*q for r,q in zip(m,[s,-t,h,-k]))
    H=block([u,a,b,x,-y,s,-t,h,-k])
    for sgn in [-1,1]:
        positive([[F("1.03")/F("1.005")*int(i==j)+sgn*r-F("1e-6")*int(i==j)
                   for j,r in enumerate(row)] for i,row in enumerate(H)])
    return z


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
        rows.append((terms,env**2))
    err=F(40000,24*2048**2)+F("1e-9")
    for j,(x,y) in enumerate(dirs):
        h=direction(j,x,y,cols)
        coeff=[h[k] for k in (1,2,4,5,6,7)]
        a=[int(t*10**15) for t in coeff]
        pairs=[(z,r) for z,r in rows if sum(i*k for i,k in zip(a,z))>0]
        selected=[z for z,r in pairs]
        prob=F(2*sum(r for z,r in pairs),4096*Q**2)
        check(abs(prob-F(".5"))+err<F(".002"))
        u=[F(2*sum(t),4096*Q**3) for t in zip(*selected)]
        lower=sum(i*z-err*abs(i) for i,z in zip(coeff,u))-F("1e-9")
        print("angle",30*j,"cells",len(selected),"contrast lower x 1e9",int(lower*10**9))
        check(lower>F(".6376"))
        limits=list(map(F,[".021",".021",".32"]))
        for k,cap in enumerate(limits):
            check(sum((abs(q)+err)**2 for q in u[2*k:2*k+2])<4*cap**2)
    check(2*F(".021")**2<F(".03")**2)
    check(F(".021")**2+F(".32")**2<F(".321")**2)


def main():
    tb=run_path(str(source("phase-035-alphabet/checks/table.py",
        "5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")))
    sp=run_path(str(source("phase-035-alphabet/checks/spectra.py",
        "c1c4927f3943fab8715fc0ac09d34f55b1351b0a7a0c16b48d26a0ecafb46981")))
    raw,_=tb["setup"]()
    check(len(raw)==8626)
    band(sp,moments(raw))
    state(".0007",".079",".025")
    state(".03",".321",".116")
    s,t,e,u=map(F,[".000053",".0001965",".00005",".3958"])
    tau=F(".00055")
    eps=F("1e-7")
    check(2*t+2*s<F(".0005"))
    check((7*F("1.26")+2)*F("2.3e-9")+F("9e-10")<eps)
    check(F(".002")+F(".08")*F(".35")+F(".92")*F(".0051")<F(".04"))
    h=F("2.06")
    tilt=(F(".398")**2+7*eps+2*h*F(".08")*F(".041"))*2*t/u
    gap=F(".08")*F(".6376")-(e*(1+2*s)+F("1.08")*s)*h-tilt-2*eps-F(".025")*(F(".08")*F(".116")+tau)
    print("tilt upper x 1e12",1+int(tilt*10**12),"gap lower x 1e12",int(gap*10**12))
    check(2*t*gap>e*(1+2*s)*u)
    n=26000000
    B,T=sharp(n,s,t)
    print("excludes",n,"B x 1e12 >=",int(B*10**12),"threshold x 1e12 <=",1+int(T*10**12))
    check(B>T)
    print("PASS")


if __name__=="__main__":
    main()
