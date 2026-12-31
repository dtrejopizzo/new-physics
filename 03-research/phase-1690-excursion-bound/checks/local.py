from fractions import Fraction as F
from itertools import combinations,product
from math import prod
from random import Random
rng=Random(1690)
def turn(t,k,d):
    c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
    a,b=(k+1)%3,(k+2)%3
    def apply(x):
        y=list(x)
        y[a],y[b]=c*x[a]-s*x[b],s*x[a]+c*x[b]
        return tuple(d*v if i<2 else v for i,v in enumerate(y))
    return apply
z=(F(0),F(0),F(1))
def sign(x,b):
    return (-x[0],-x[1],x[2]) if b else x
def transfer(ts,bits):
    x=z
    for t,b in zip(ts,bits):
        x=sign(t(x),b)
    return x[2]
def check(ts):
    a=[t(z)[2] for t in ts]
    start=0 if abs(prod(a[6:]))<=abs(prod(a[:6])) else 6
    pairs=list(combinations(range(start,start+7,3),2))
    total=0
    for i,j in pairs:
        beta=sum(transfer(ts[i:j],[b]*(j-i)) for b in (0,1))/2
        if j-i==3:
            # Average the fresh sign at i+1 and propagate it to j−1.
            assert beta==sum(transfer(ts[i:j],[b,b,0]) for b in (0,1))/2
        total+=prod(a[:i]+a[j:])*beta
    for s in [-1,1]:
        assert 1+s*total/len(pairs)>=(1+s*prod(a))/8
for n in range(80):
    check([turn(F(rng.randint(-4,4),3),rng.randrange(3),rng.choice([F(1),F(1,2)])) for j in range(12)])
for t in [F(0),F(1),F(1,10000),F(10000)]:
    check([turn(t,0,1) for j in range(12)])
print("84 cell comparisons passed")
