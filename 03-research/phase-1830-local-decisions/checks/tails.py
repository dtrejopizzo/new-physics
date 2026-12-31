"""Exact multiscale algebra controls. No test of infinite limits."""
from fractions import Fraction as F
from itertools import product
count=0
for n in range(2,14,2):
    for exponent in (n//2,n*n):
        p=[F(1,2**(2*(exponent+k))) for k in range(1,n+1)]
        # d times sqrt(n), so block cost before normalization is n.
        v=[2**(exponent+k) for k in range(1,n+1)]
        assert sum(a*x*x for a,x in zip(p,v))==n
        for mask in product((0,1),repeat=n):
            b=[a*i for a,i in zip(p,mask)]
            assert sum(a*x for a,x in zip(b,v))**2<=4*sum(b)
            count+=1
for j in range(2,100):
    for c,s in [(F(1),F(0)),(F(3,5),F(4,5)),(F(0),F(1))]:
        assert sum(F(1,4**i)*(h*2**i/4)**2 for i,h in [(j,c),(j+1,s)])==F(1,16)
print(count,"subset bounds and 294 endpoint rotation controls passed")
