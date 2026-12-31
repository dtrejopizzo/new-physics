from fractions import Fraction as F
from math import comb
for r in range(1,41):
    assert F(r+1,comb(2*r,r))<=1
    assert F(1,r+1)==1-F(r,r+1)
for n in range(1,65):
    assert 2**(n-1)<2**n
assert F(2,3)*F(-1,4)+F(1,3)*F(-1,2)==F(-1,3)
assert F(572,1250)*625*F(3,2)==429
assert F(572,1250)*625*F(9,2)==1287
# exp(.7)>2
x=F(7,10)
assert 1+x+x*x/2+x**3/6>2
assert F(185,100)**2>2*(1+x)
assert F(208,10)**2>429 and 36**2>1287
risk=(F(208,10)+36+F(3,4)*F(285,100))**2*16/100000
assert risk<F(56,100)
print('d=2, N=100000, pi/4, squared risk upper',risk)
