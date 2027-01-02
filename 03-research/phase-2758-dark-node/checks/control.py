"""Arcsine average of the first real profile, normalized to probability."""
from fractions import Fraction as F
from math import factorial as fac,comb
def atan(n):return sum(F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(15))
p=F('3.141592653589793')
assert abs(16*atan(5)-4*atan(239)-p)+F(20,31*5**31)<F(1,10**15)
c=[(-1)**k*(p/2)**(2*k)/fac(2*k) for k in range(16)]
s=F(0)
for j in range(24):
    moment=sum(comb(2*j,2*k)*F(21,20)**(2*j-2*k)*
        sum(a*F(2,2*i+2*k+1) for i,a in enumerate(c)) for k in range(j+1))
    s+=(-1)**j*p**(2*j)/fac(2*j)*F(comb(2*j,j),4**j)*moment
err=F(6,10**15)+2*(F(2**32,fac(32))+2*F(7**48,fac(48)))
print('lower and upper in 1e-12 units',(s-err)*10**12//1,(s+err)*10**12//1+1)
assert abs(s)>err
