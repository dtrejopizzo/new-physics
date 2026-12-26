"""Two weight choices on the same four displacements. Standard library only."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from runpy import run_path
from contextlib import redirect_stdout
from io import StringIO

def check(x):
    if not x:
        raise ArithmeticError("receiver reversibility certificate")

path=Path(__file__).resolve().with_name("cross.py")
check(sha256(path.read_bytes()).hexdigest()=="80ea11e5e776875ac4e79d6b4bb4ad80d3597ca06387efc27885700953aab020")
with redirect_stdout(StringIO()):
    ref=run_path(str(path))
A,p,pd,det,report=[ref[k] for k in ("A","p","pd","determinant","report")]
ix=range(4)
I=[[F(i==j) for j in ix] for i in ix]

def add(A,B,scale=1):
    return [[x+scale*y for x,y in zip(r,s)] for r,s in zip(A,B)]

def mul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]

def scale(A,s):
    return [[x*s for x in r] for r in A]

def projector(a,b,brackets,kappa):
    M=[[A[i][j]*(a if i<2 else -b)/A[i][i] for j in ix] for i in ix]
    def poly(x):
        return det(add(M,I,-x))
    intervals=[]
    for l,r in brackets:
        l,r=F(l),F(r)
        check(poly(l)*poly(r)<0)
        for _ in range(80):
            c=(l+r)/2
            if poly(l)*poly(c)<0:
                r=c
            else:
                check(poly(c)!=0)
                l=c
        check(-20<l<r<20 and r-l<F("1e-20"))
        check(not intervals or intervals[-1][1]+F(".001")<l)
        intervals.append((l,r))
    check(intervals[1][1]<-kappa and intervals[2][0]>kappa)
    # Spectral projection via Lagrange polynomials at left endpoints.
    x=[t for t,_ in intervals]
    P=scale(I,0)
    for i in (2,3):
        D=I
        for j in ix:
            if i!=j:
                D=mul(D,scale(add(M,I,-x[j]),1/(x[i]-x[j])))
        P=add(P,D)
    check(6*40**2*1000**3*F("1e-20")<F("1e-6"))
    opt=[2*b+sum(t[j] for t in intervals[2:]) for j in (0,1)]
    report("conditional support "+str(a)+" "+str(b),*opt)
    report("incident support "+str(a)+" "+str(b),*(v*p for v in opt))
    return P,opt

P,x=projector(10,1,[(-1,"-.1"),("-.1",0),(0,1),(1,20)],F(".00082"))
Q,y=projector(1,10,[(-20,-1),(-1,0),(0,".1"),(".1",1)],F(".009"))
H=add(P,Q,-1)
pd(add(mul(list(zip(*H)),mul(A,H)),A,-F(".71")**2))
check(F(".71")-2*F("1e-6")>F(".70"))
print("signed gaps above .00082 .009 and real-plane separation above .70")
report("conditional joint sum",x[0]+y[0],x[1]+y[1])
report("conditional classical ceiling",11*ref["lo"],11*ref["hi"])
check(x[0]+y[0]-11*ref["hi"]>11)
check(8*F(1,5)*(1+2/(F(".19")*F(".70")**2))<36)
# A Haar-rotated real simplex has simultaneous strict score slack.
check(20**2*128*F(".1")**3<9*F("3.14")**2)
# Two quadrature families, no conditional sampling. 16 independent groups.
check(F("1.415")**2>2)
bias=16*2*F("1.415")*F(5,4)*F(".0001")
ceiling=F("7.8")
target=16*F(".998")-8
cut=F("7.90")
margin=F(".062")
check(ceiling+bias+margin<cut<target-bias-margin)
n=250000
exponent=2*n*margin**2/200
term=total=F(1)
for j in range(1,50):
    term*=exponent/j
    total+=term
check(F(1)/total<F(".000068"))
print("two basis test",16*n,"incidents, threshold 7.90, one-sided error below .000068")
print("PASS")
