from fractions import Fraction as F
from math import comb
for n in range(3,101):
    a=F(1,n-1)
    pairs=comb(n,2)
    ratio=F(n,2*(n-1))
    assert F(n*n,4*pairs)==ratio
    assert F(1,2)<ratio<=F(3,4)
    assert (1+a)*(1-a)>0 and 1-(n-1)*a==0
    if n==3:
        assert a*a*ratio==F(3,16)
        assert a*a==F(1,4)
        assert 1/ratio==F(4,3)
print('three paths: worst contrast Fisher coefficient 3/16 vs 1/4')
print('complete graph identities checked for sizes 3 through 100')
