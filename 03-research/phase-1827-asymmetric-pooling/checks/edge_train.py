from fractions import Fraction as F
from math import comb
n=50000
assert 32*F(22,7)<101
tail=F(101,1024)**25*F(1125,2048)**7
swap=32*n*tail
assert 4*n*swap<F(1,1000)
P=500000
cross=F(16,3*(P-1))
tv=n*cross**2+swap
L2=2000
upper=F(394,100)+L2*tv
lower=F(10125,2546)*(1-upper/L2)**2
assert lower>upper
print('unfiltered local parity: period',P,'scaled minimax > 3.94')
P=12
blocks=F(16*n*2,6*(P-1)*P**14)
assert 4*n*(blocks+swap)<F(1,1000)
assert F(10125,2546)-F(1,1000)>F(397,100)
print('seven moments: period',P,'scaled minimax > 3.97')
assert F(2**64,comb(64,32))*F(2149,2048)**14<25
g=5
v=g*101
a=v*101
dv=v*F(9,4)+F(g**3*12,2)
da=a*F(9,4)+F(3*g*g*v*12,2)+F(3*g**5*56,4)
assert g*F(9,4)+dv/100<32 and dv+da/100<7000
print('command < 32, slew < 7000, controlled risk < 3.931')
