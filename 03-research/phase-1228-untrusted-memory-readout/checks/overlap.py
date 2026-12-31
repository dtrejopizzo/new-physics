"""Exact subset thinning coefficients including arbitrary fabricated triples."""
from fractions import Fraction as F
from math import comb
from itertools import product
def coef(n,r,d):
    return sum((-1)**(d-j)*comb(d,j)*F(comb(r,j)*comb(3-r,d-j),
             comb(n,j)*comb(10-n,d-j)) for j in range(d+1)
             if j<=n and d-j<=10-n)
count=0
for k,l in product(range(5),repeat=2):
    n=1+k+l
    for r in range(max(0,n-7),min(n,3)+1):
        x=coef(n,r,2)*F(k-l,2) if 2<=n<=8 else F(0)
        assert abs(x)<=1,(k,l,r,x)
        if k==2:
            y=coef(n,r,3)
            assert abs(y)<=1 and (1 if y>=0 else -1)*x>=2*abs(y)-1,(k,l,r,x,y)
            print(n,r,x,y)
        count+=1
print(count,'cases')
