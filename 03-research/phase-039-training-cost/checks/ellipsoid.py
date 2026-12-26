"""Five real coordinates, several admissible ellipsoids. Run from phase 039."""
from fractions import Fraction as F
from math import isqrt

def check(test):
    if not test:
        raise ArithmeticError("radial comparison")

def root(x):
    n=10**24
    y=isqrt(int(x*n*n))
    check(y*y<=x*n*n<(y+1)**2)
    return F(y,n),F(y+1,n)

def atan(q):
    terms=[F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(20)]
    return sum(terms),sum(terms[:-1])

a,A=atan(5)
c,C=atan(239)
pi,Pi=16*a-4*C,16*A-4*c
check(3<pi<Pi<4)

def series(x,df=False):
    # Taylor at zero for exp(-x) or its integral against u^4 at x*u^2.
    check(0<x<32)
    t=F(1)
    v=F(0)
    for n in range(122):
        v+=t/(2*n+5) if df else t
        if n==120:
            hi=v
        t*=-x/(n+1)
    check(0<v<hi)
    return v,hi

def Q5(t):
    lo,hi=series(t/2,True)
    a=1-hi*t*t*root(2*t/pi)[1]/3
    b=1-lo*t*t*root(2*t/Pi)[0]/3
    check(0<a<b<1 and b-a<F('1e-18'))
    return a,b

def report(key,L,H):
    n=10**9
    print(key,(L*n).__floor__(),(H*n).__ceil__(),"units 1e-9")

from hashlib import sha256
from pathlib import Path
from runpy import run_path

h,s,e,u,T,rho=map(F,(".00042",".000030",".00005",".421","3.25",".781"))
b,q,k,delta,z,w=map(F,("4.2","3",".0072","1.35",".077",".45"))
ell=F(".9972")
caps=list(map(F,(".519",".227",".132")))
B=F("1.119")
R=F("2.6")

def positive(A):
    while A:
        v=A[0][0]
        check(v>0)
        A=[[r[j]-r[0]*A[0][j]/v for j in range(1,len(A))] for r in A[1:]]

def matrix():
    path=Path(__file__).resolve().with_name("table.py")
    if not path.is_file():
        path=path.parent.parent.parent/"phase-035-alphabet/checks/table.py"
    check(sha256(path.read_bytes()).hexdigest()=="5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")
    raw,_=run_path(str(path))["setup"]()
    check(len(raw)==8626)
    L=list(map(F,".011763 .003188 .004044 -.003286 .033571 -.111169 1 0".split()))
    m,n=F("-.003502086563"),F(".001535671497")
    a,x,y,c,g,t,_,_=L
    diag=-a-c-2*(g*m-t*n+F("-.000762402883"))
    check(diag**2+x*x+y*y+g*g+t*t<F(".12")**2)
    check(F("1.003")*(F(".12")+F("1.05")*F(".005"))<F(".13"))
    M=[[0]*5 for _ in range(5)]
    S=J=K=0
    for row in raw:
        p,a,x,y,c,g,t,_,_=row
        l=abs(round(sum(v*i for v,i in zip(L,row[1:]))/p,10))
        v=[p,x/2,-y/2,g/2+p*m,-t/2+p*n]
        d=root(p*p/2+sum(y*y for y in v[1:])/8)[0]
        check(d>0 and l<14)
        S+=l*d
        J+=p*l*l
        K+=p*l**4
        for i in range(5):
            for j in range(5):
                M[i][j]+=round(l*v[i]*v[j]/d,16)
    check((J+F("196e-8"))<ell*u*u)
    check(J-F("196e-8")>F(".17672"))
    a0=F(".17672")
    check(K+14**4*F("1e-8")<F(".868")**2)
    check((F(".868")+14*F(".000002"))**2<u*u*F("4.3"))
    check((a0-F(".000002")**2)**2>F(".996")*u*u*(1+s)*(a0+F("4.3")*s))
    for idx,cap in zip((range(5),range(1,5),range(1,3)),caps):
        positive([[(cap*F(".995")*u*u-F("1e-8"))*(i==j)-M[i][j]*S for j in idx] for i in idx])
    check(S<1 and 5*8626*F("1e-16")<F("1e-8"))
    print("real matrix caps",*(int(v*1000) for v in caps),"units 1e-3, ell below .9972")
    print("center raw information on f exceeds .996 times 4h^2")

def geometry():
    check((3*14*F("1e-8")*F("1.003")+F(".000002"))*R<u*F(".000020"))
    check(h*(B+F(".000020"))+s<=F(".0005"))
    check(h*h*T*T<s and R<T-w)
    a0,r0=F(".05087"),F(".122")
    check(r0*r0-(F(".04993")/u)**2<F(".029")**2)
    bound=F(".13")*r0+F("1.05")*F(".029")
    check(F(".08")*F(".6387")-F("2.10")*e-2*h*R*bound-F(".0000021")>a0)
    check(F(".04993")*(u*r0)**4>a0**5)
    check(F(5,16)*(e*(1+s)*u)**5<(rho*h*a0)**5)
    print("admissible extent <= 2.6, success radius <= .781")

def escape():
    inv=[]
    for i in range(30,47,4):
        eta=F(i,100)
        row=[]
        for a in caps:
            radius2=(2*eta*B-a)/eta**2
            check(0<radius2<R*R)
            row.append(1/radius2)
        inv.append(row)
    total=0
    for i in range(1,65):
        t=F(i,64)
        l=F(i-1,64)
        mass=(3*(t-l)-t**3+l**3)/16
        for j in range(1,9):
            v=F(j,8)
            arg=b/min(a*t*t+(1-t*t)*(c*v+d*(1-v)) for a,c,d in inv)
            total+=mass*(1+int(Q5(F(int(arg*10**5),10**5))[1]*10**12))
    return total/10**12

def count(N):
    M=4*N*h*h*ell
    c=s/(4*h*h)
    j=b+(M+delta)/5
    check(h*h<z*z*s and c*z*z<1 and T*z<1 and q*z*z<2*(1-T*z)**2)
    check(k/(1+k*T*T)*(c/(1+k*T*T)-q/(2*(1-T*z)))>F(1,4))
    check(j*rho*rho>4 and b>2*q*k*M)
    factor=1/(b*(j*rho*rho-4))
    ratio=b/(b-2*q*k*M)
    curv=factor*series(1+q*delta)[1]*ratio**2*root(ratio)[1]/q
    edge=factor*(30/w**2+24/((T-w)*w))*Q5(b*(T-w)**2)[1]
    tail=Q5(j*rho**2)[0]
    outside=escape()
    floor=tail-curv-edge
    limit=F(".05")+F(".95")*outside
    print("escape, curvature, cutoff upper x 1e9",*(1+int(x*10**9) for x in (outside,curv,edge)))
    print("tail lower, failure lower, allowed upper x 1e9",int(tail*10**9),int(floor*10**9),1+int(limit*10**9))
    check(floor>limit+F(".001"))
    print("excluded through",N,"PASS")

if __name__=="__main__":
    geometry()
    matrix()
    count(91000000)
