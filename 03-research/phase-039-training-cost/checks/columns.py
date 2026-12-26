"""Five and ten real perturbation coordinates on a pure reference column."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from math import isqrt
from runpy import run_path

def check(x):
    if not x:
        raise ArithmeticError("column certificate")

path=Path(__file__).resolve().with_name("coherent.py")
check(sha256(path.read_bytes()).hexdigest()=="2d861cc18bf5e87af18d0b997692872f3f3c867d2f69550f8215dcc4318871b7")
fc=run_path(str(path))
source,forms,positive,block,m,G=[fc[k] for k in "source forms positive block m G".split()]
tb=run_path(str(source("phase-035-alphabet/checks/table.py",
    "5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")))
sp=run_path(str(source("phase-035-alphabet/checks/spectra.py",
    "c1c4927f3943fab8715fc0ac09d34f55b1351b0a7a0c16b48d26a0ecafb46981")))
Q,pi,cis=[sp[k] for k in ("Q","PI","cis")]
L=[list(map(F,row.split())) for row in [
    ".011763 .003188 .004044 -.003286 .033571 -.111169 1 0",
    "-.003928 -.000247 -.003484 .006593 .113843 .030926 0 1"]]
D=list(map(F,".904 .00585 .0901 -.024 .0686 -.04 .096 .0082 .0004".split()))

def bound(A,c,g):
    positive([[c*u-x-g*(i==j) for j,(u,x) in enumerate(zip(r,s))]
              for i,(r,s) in enumerate(zip(G,A))])

def moments():
    raw,_=tb["setup"]()
    check(len(raw)==8626)
    C=[[0]*9 for _ in L]
    Z=[[0]*9 for _ in L]
    B=[[0]*2 for _ in L]
    J=[[[0]*a for _ in range(a)] for a in (1,2)]
    for row in raw:
        p=row[0]
        e=forms(row)
        d=sum(a*b for a,b in zip(e,D))+sum(a*b for a,b in zip(e[3:],D[3:]))
        check(p>0 and d>0)
        h=[round(sum(a*b for a,b in zip(w,row[1:]))/p,10) for w in L]
        check(sum(a*a for a in h)<14**2)
        for i,x in enumerate(h):
            for j,y in enumerate(e):
                C[i][j]+=x*y
            for j,y in enumerate(h):
                B[i][j]+=p*x*y
        for k in range(2):
            g=h[:k+1]
            t=sum(a*a for a in g)
            z=F(max(1,isqrt(int(t*p/d*10**20))),10**10)
            check(z<10 and t<45*z)
            for i,y in enumerate(e):
                Z[k][i]+=z*y
            for i,x in enumerate(g):
                for j,y in enumerate(g):
                    J[k][i][j]+=round(p*x*y/z,16)
    for c in C:
        check(sum(x*x for x in (c[0],*c[3:7]))<F(".0000008")**2)
    for U,cap in zip([B,*J],map(F,[".1771",".299",".2355"])):
        positive([[cap*(i==j)-x for j,x in enumerate(r)] for i,r in enumerate(U)])
    for z,c in zip(Z,map(F,[".2995",".4708"])):
        bound(block(z),c,F(".000001"))
    print("two-axis squared norm below .1772, weighted drift factors .2995 .2991 and .4708 .2356")

def angle(i,n):
    return tuple(F(a,Q) for a in cis(i*pi//n))

def direction(x,y):
    z=[x*a+y*b for a,b in zip(*L)]
    check(sum(map(abs,z))<2)
    a,x,y,b,s,t,h,k=z
    u=-a-b-2*sum(r*q for r,q in zip(m,[s,-t,h,-k]))
    H=block([u,a,b,x,-y,s,-t,h,-k])
    for sign in (-1,1):
        positive([[F("1.05")/F("1.005")*int(i==j)+sign*r-F("1e-6")*int(i==j)
                   for j,r in enumerate(row)] for i,row in enumerate(H)])
    return z

def masks():
    rows=[]
    N=16384
    for i in range(N):
        t=Q//20+(2*i+1)*Q//N
        a,b=2*pi*t//Q,32*isqrt(t*Q)
        env=cis(pi*(t-21*Q//20)//(2*Q))[0]
        terms=[]
        for ang,z in zip([a,-b,-a-b],[(0,0),m[:2],m[2:]]):
            xx,yy=cis(ang)
            terms.extend([2*env**2*(xx-int(Q*z[0])),2*env**2*(-yy+int(Q*z[1]))])
        rows.append(terms)
    err=F(40000,24*(N//2)**2)+F("1e-9")
    for j in range(24):
        x,y=angle(j,24)
        h0=direction(x,y)
        h1=direction(-y,x)
        coeff,other=[[v[k] for k in (1,2,4,5,6,7)] for v in (h0,h1)]
        a=[int(t*10**15) for t in coeff]
        pairs=[z for z in rows if sum(i*k for i,k in zip(a,z))>0]
        vals=[F(2*sum(t),N*Q**3) for t in zip(*pairs)]
        lower=sum(i*z-err*abs(i) for i,z in zip(coeff,vals))-F("1e-9")
        upper=abs(sum(i*z for i,z in zip(other,vals)))+sum(abs(i)*err for i in other)+F("1e-9")
        check(lower>F(".6387") and upper<F(".00044"))
    print("24 masks above .6387 with cross below .00044")

def margins():
    check((2+14)*F("2.3e-9")+F("3e-10")<F("1e-7"))
    check(2*(F(".0000008")+2*14*F("1e-8"))**2<F(".995")*F(".000002")**2)
    check(F(".1771")+2*196*F("1e-8")<F(".1772")<F(".421")**2)
    check(F(".2995")*F(".2991")<(F(".421")*F(".712")-F(".000002"))**2)
    check(F(".4708")*F(".2356")<(F(".421")*F(".792")-F(".000002"))**2)
    delta=F("2.10")*F(".00055")+F(".0000021")
    check(F(".08")*F(".6387")-delta>F(".04993"))
    check(F(".08")*F(".00044")+delta<F(".001194")<F(".024")*F(".04993"))
    print("drift factors .712 and .792, longitudinal above .04993 and transverse below .001194")

if __name__=="__main__":
    margins()
    moments()
    masks()
    print("PASS")
