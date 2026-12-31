from fractions import Fraction as F
from math import comb
for r in range(1,33):
    for k in range(1,r+1):
        assert F(comb(r-1,k-1),comb(r,k))==F(k,r)
        assert F(comb(r-1,k-1),comb(r,k-1))==F(r-k+1,r)
        for s in (F(1,4),F(r,r+1)):
            g=1-s*F(r+1,r)
            assert s*F(k,r)==(1-g)*F(k,r+1)
            assert s*F(r-k+1,r)==(1-g)*(1-F(k,r+1))
for x in (-1,0,1):
    assert 4*(F(1,8)+F(1,16)+F(x,8))-1==-F(1,4)+F(x,2)
C=F(572,1250)
for g,cap in [(F(5,8),30),(F(1,2),46)]:
    risk=2*C*625/(50000*g*g)
    assert risk<F(cap,1000)
    print('g floor',g,'risk upper',risk)
