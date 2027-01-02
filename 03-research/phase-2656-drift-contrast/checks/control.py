"""Exact design and inherited cost margins. No fitted inputs."""
from fractions import Fraction as F
from itertools import product

def residual(s):
    n=len(s)
    j=[2*i+1-n for i in range(n)]
    return sum(s)-F(sum(s)**2,n)-F(sum(a*b for a,b in zip(s,j))**2,sum(a*a for a in j))

for n in (4,8,12):
    best=max(residual(s) for s in product((0,1),repeat=n))
    assert best==residual((0,1,1,0)*(n//4))==n//4
    print('exact affine maximum',n,best)
n=100000
r=residual((0,1,1,0)*(n//4))
b=residual((0,)*(n//2)+(1,)*(n//2))
assert b==F(n*(n*n-4),16*(n*n-1))
assert r==25000 and r/b>4
print('affine information factors',r,b)
hi=F(3935083,10**6)
lo=F(3994154,10**6)
assert (lo-hi)*n/r==F(236284,10**6)
print('normalized joint cost gap exceeds', (lo-hi)*n/r)
