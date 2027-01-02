from fractions import Fraction as F
from math import isqrt
from itertools import permutations
class I:
    def __init__(s,x,y=None):
        s.l=F(x)
        s.h=F(y) if y is not None else s.l
    def __add__(s,t):
        t=box(t)
        return I(s.l+t.l,s.h+t.h)
    __radd__=__add__
    def __neg__(s):return I(-s.h,-s.l)
    def __sub__(s,t):return s+-box(t)
    def __rsub__(s,t):return box(t)+-s
    def __mul__(s,t):
        t=box(t)
        a=[x*y for x in (s.l,s.h) for y in (t.l,t.h)]
        return I(min(a),max(a))
    __rmul__=__mul__
    def __truediv__(s,t):
        t=box(t)
        assert t.l>0
        return s*I(1/t.h,1/t.l)
    def root(s):
        def r(x):return isqrt(int(x*10**30))
        return I(F(r(s.l),10**15),F(r(s.h)+1,10**15))
def box(x):return x if isinstance(x,I) else I(x)
def data(x):return I(x)+I('-0.000000001','0.000000001')
H,K=data('.0395829892'),data('.2258589473')
x,y=data('.07939956385'),data('.01577082409')
w=(x*x+y*y).root()
a,b=1+H,1+K
v=a*b-w*w
s=((a+b)*(a+b)-4*w*w).root()
f=I('1.1159803384','1.1159803385')
l=H.root()
m=w/l
n=(K-m*m).root()
assert (s/v).l>F(17,10)
def form(z):
    p,q,r,t,u,j=z
    c=p*p+r*r+u*u
    d=q*q+t*t+j*j
    h=p*q+r*t+u*j
    B=2*l*p
    E=2*(m*q+n*t)
    R=l*q+m*p+n*r
    X=b*B-w*R
    Y=b*R-w*E
    Z=a*R-w*B
    W=a*E-w*R
    V=b*c+a*d-2*w*h-(X*X+2*Y*Z+W*W)/(2*v)
    return (f-I(1)/(2*s))*V-(2*a*c+2*b*d-4*w*h-B*B-E*E+2*R*R)/(4*s)-I('.513')*c-I('.313')*d+I('.2')*h-I('.04')*(c+d)
basis=[[int(i==j) for j in range(6)] for i in range(6)]
for block in (basis[:4],basis[4:]):
    M=[[(form([x+y for x,y in zip(i,j)])-form([x-y for x,y in zip(i,j)]))/4 for j in block] for i in block]
    for k in range(1,len(M)+1):
        det=I(0)
        for perm in permutations(range(k)):
            h=I(1)
            for i,p in enumerate(perm):
                h=h*M[i][p]*(-1)**sum(q>p for q in perm[:i])
            det+=h
        print(k,int(det.l*10**9))
        assert det.l>0
