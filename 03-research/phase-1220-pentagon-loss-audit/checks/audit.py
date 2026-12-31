"""Exact edge, multiplier and rational threshold checks."""
from fractions import Fraction as F
from itertools import combinations
from math import factorial
c=[(0,0),(1,0),(0,1),(0,-1),(-1,0)]
for n,(x,y) in enumerate(c):
    assert c[2*n%5]==(-y,x)
for j,k in combinations(range(5),2):
    products=[]
    for l in range(5):
        x,y=(a-b for a,b in zip(c[(l-k)%5],c[(l-j)%5]))
        u,v=c[(k-j)%5]
        products.append((x*u+y*v,y*u-x*v))
    assert sorted(products)==sorted([(-1,0)]*2+[(1,-1)]*2+[(0,2)])
    assert products[j]==products[k]==(-1,0)
print('All 50 products and 5 multiplier entries verified')
lo,hi=F(1414,1000),F(1415,1000)
assert lo**2<2<hi**2
assert (12+5*hi)/80<F(239,1000)
assert (2+lo)/10>F(341,1000)
gap=F(51,1000)
err=F(1,2000)
threshold=F(85,10000)
assert threshold-err==gap/3-err-threshold==F(8,1000)
assert 100000*(threshold-err)**2/2==F(16,5)
assert sum(F(3**i,factorial(i)) for i in range(9))>20
assert (1/hi-F(29,100))/32>threshold
print('Trusted margins 1/125, exponent 16/5, leaked-probe attack exceeds threshold')
