from fractions import Fraction as F
from math import isqrt
d=10**8
a,b=[F(isqrt(k*d*d),d) for k in (24,99)]
e=F(1,d)
assert a*a<=24<(a+e)**2 and b*b<=99<(b+e)**2
lo=(a+b+5)**2
hi=(a+b+5+2*e)**2
q=F(4,5)
fixed=2880*(F(1,4)-q*q/64)/(q*q)
assert fixed==1080 and hi<400 and 99*a>b+e
assert fixed/hi>F(274,100)
print('adaptive lower and upper',lo,hi)
print('fixed lower',fixed,'ratio lower',fixed/hi)
