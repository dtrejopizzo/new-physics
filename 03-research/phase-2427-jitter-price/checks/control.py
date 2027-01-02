from fractions import Fraction as F
from itertools import product
from math import isqrt
p=F(22,7)
assert 1-5*(p/20)**2/8>F(98,100)
v=F(1,400)
for m in range(1,13):
    assert F(sum(sum(e)**2 for e in product((-1,1),repeat=m)),400*m*m*2**m)==v/m
for D in (1024,100000,10**9):
    z=(3*p*p*v/4)**2*D
    m=isqrt(z.numerator//z.denominator)
    m+=int(m*m<z)
    assert (m-1)**2<z<=m*m
    print(D,m)
