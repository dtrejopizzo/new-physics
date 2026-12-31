from fractions import Fraction as F
from math import comb
from itertools import product
n=2*5555
tv=F(19,1000)
assert F(4,n+1)+F(3,4)**n<tv**2
print('TV below',tv,'risk above',(1-tv)/2)
# Exhaust all iid two-sign marks, kernel x*y/2 and observed signs.
# The two-sided shuffle of a product over l fixed indices is
# 2^-l times the product of the averaged subset monomials.
for m in range(1,7):
    def coeff(w):
        a=[1]
        for v in w:
            a=[u+v*t for u,t in zip(a+[0],[0]+a)]
        return [F(x,comb(m,j)) for j,x in enumerate(a)]
    polys=[coeff(w) for w in product((-1,1), repeat=m)]
    for j in range(m+1):
        assert sum(a[j]**2 for a in polys)==F(2**m,comb(m,j))
    # Average over independent commands, two shuffled lists via orthogonality
    bound=sum(F(1,2**j*comb(m,j)) for j in range(1,m+1))
    assert bound<=F(1,m)+F(1,2**m)
    for a in polys:
        for b in polys:
            vals=[sum(comb(m,j)*c[j]*a[j]*b[j]/2**j for j in range(m+1)) for c in polys]
            assert min(vals)>=0 and sum(vals)==2**m
    print('binary shuffle size',m,'passed')
