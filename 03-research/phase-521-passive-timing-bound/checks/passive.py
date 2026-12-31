from fractions import Fraction as F
d=16
pi=F(22,7)
g=F(16,15)
def sinc(x):
    u=(x*pi)**2
    return max(0,1-u/6+u**2/120-u**3/5040)
assert F(1,60)**2<4*F(1,6)*F(3,5040)
from math import isqrt
pairs=sum((d-k)*sinc(F(k,d)) for k in range(3,d))
for L in (0,1,4,16,64):
    s=F(1,4+L)
    c=1-pi**2/32
    u=F(8,30)*s**7
    integral=F(2,7)*F(isqrt(u.numerator*10**40//u.denominator),10**20)
    gap=4*pairs*integral*c*c/(d**3*g*F(8,5)*8)
    print(L,int(gap*10**15))
    assert gap>0
