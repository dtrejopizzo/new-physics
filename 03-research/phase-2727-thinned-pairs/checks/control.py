from fractions import Fraction as F
from itertools import combinations
def subsets(t):
    for n in range(len(t)+1):
        yield from map(frozenset,combinations(t,n))
def scores(t):
    w={2:F(8,3),3:F(1)}.get(len(t),F(0))
    k=w*(2 if len(t)==3 else 1)
    return (w,k*((0 in t)-(1 in t)),k*((2 in t)-(3 in t)))
def diff(t,s):
    return [sum((-1)**len(j)*scores(t-j)[i] for j in subsets(s)) for i in range(3)]
def bound(p):
    vw=vr=dev=F(0)
    for t in subsets(range(4)):
        w=r=b=F(0)
        for s in subsets(t):
            if not s: continue
            a,x,y=diff(t,s)
            f=(p/(1-p))**len(s)
            w+=f*a*a
            r+=f*((abs(x)+abs(a)*F(151,1000))**2+(abs(y)+abs(a)*F(151,1000))**2)
            b+=f*abs(a)
        vw=max(vw,w)
        vr=max(vr,r)
        dev=max(dev,b)
    assert vw<F(15,1000) and vr<F(38,1000) and dev<F(6,1000)
    print(vw,vr,dev)
bound(F(1,1000))
N=100000
r=F(1,15000)
m=F(399,1000)+F(399,1000)**2/3
assert 9*N*(m-F(42,100))**2/16>50
assert F(210**2,2*(750+210))>22
assert F(8,3)**22>2**30
inv=1/m+8/(9*F(42,100)*N*m*m)
for g in [F(994,1000),F(99,100)]:
    var=inv*(4+4*r*r/3+F(38,1000)*50000/42000)/(g*F(995,1000))**2
    risk=var*F(1007,1000)+N*r*r*F(1007,7)+F(18,100)*N*(F(1,2**30)+F(1,2**50)+F(N,10**14))
    print(g,risk)
    if g==F(994,1000): assert risk<F(928,100)
    else: assert risk>F(935,100)
