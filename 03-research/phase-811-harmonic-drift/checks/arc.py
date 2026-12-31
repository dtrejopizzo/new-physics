from fractions import Fraction as F
from itertools import product
from math import gcd
# K=2 separation polynomial at d=pi/2
for i in range(101):
    x=F(i,100)
    assert x-(2*x*x-1)/2==F(1,2)+x*(1-x)
# equality distribution on angle 0 and endpoints +/- pi/2
assert F(1,3)-F(2,3)==-F(1,3)
# integer root sums vanish through order K by equal multiplicities
for k in range(1,25):
    for j in range(1,k+1):
        n=k+1
        g=gcd(j,n)
        residues=[(i*j)%n for i in range(n)]
        assert n//g>1 and all(residues.count(i)==g for i in range(0,n,g))
for k in range(1,5):
    for f in product(range(-k,k+1),repeat=5):
        if sum(f) or not any(f):
            continue
        i=max(j for j,a in enumerate(f) if a)
        assert i>0 and 1<=abs(sum(f[i:]))<=k
print('K=2 margin',F(1,3))
print('root multiplicities through K=24 and five-step terminal frequencies through K=4 OK')
