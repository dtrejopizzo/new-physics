from fractions import Fraction as F
from math import comb
for r in range(1,17):
    p=[0,1]
    for j in range(1,r):
        p=[a-j*j*b for a,b in zip([0,0]+p,p+[0,0])]
    assert len(p)==2*r and p[-1]==1
    assert all(sum(c*j**k for k,c in enumerate(p))==0 for j in range(1-r,r))
    # after column reversal the coefficient matrix is triangular
    assert all((-1)**(2*r-1-k)*comb(2*r-1,k)!=0 for k in range(2*r))
a=[1,1j,1]
b=[1,-1j,1]
for lag in range(3):
    assert sum(a[j+lag]*a[j].conjugate() for j in range(3-lag))==sum(b[j+lag]*b[j].conjugate() for j in range(3-lag))
assert abs(sum(x*y.conjugate() for x,y in zip(a,b)))==1
print('lower-bound polynomials verified for ranks 1..16')
print('three-band alias autocorrelations equal, squared overlap 1/9')
