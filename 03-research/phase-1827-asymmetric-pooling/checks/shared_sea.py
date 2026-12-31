from fractions import Fraction as F
from math import comb, factorial
n=50000
assert sum(F(3**k,factorial(k)) for k in range(12))>20
q=F(1,20)
period=12
sea=16*n*q**(period-1)/((1-q**(2*(period-1)))*(1-q**period))
assert F(24*22,7)<76
tail=F(76,512)**24
swap=8*n*4*tail
cost=4*n*(swap+sea)
assert cost<F(1,1000)
assert F(393,100)+cost<F(394,100)<F(397,100)<F(10125,2546)-cost
assert 2**48<9*comb(48,24)
g=3
v=3*76
a=3*76**2
dv=v*F(9,4)+F(g**3*12,2)
da=a*F(9,4)+F(3*g*g*v*12,2)+F(3*g**5*56,4)
assert g*F(9,4)+dv/100<15 and dv+da/100<3000
print('period 12, slots',n,'band [512,1536]')
print('scaled risk transfer cost < 1/1000')
print('controlled < 3.94, independent > 3.97')
print('rotating envelope command < 15, slew < 3000')
