"""Rational resource, visibility and risk checks."""
from fractions import Fraction as F
from math import factorial
a,g=F(3,4),3
delta=F(1,500)
b=a*(1-10*a*a/36)-2*a*delta
assert b>F(629,1000)
assert (1-4*delta/3)*F(101,100)**2>1
assert F(101,100)**2+2<4
assert 505**2+80<506**2
assert 5*506+10**3/2<3100
assert F(10)+F(3100,1000)<14
eps=F(1,100)
gap=g*(2*b-a)-eps
assert gap>0 and g*a+eps<3
x=gap/2
D2=(1-x*x/2+x**4/24)**2+F(1,25)**2
s=(1-(g*(a-b)+eps)**2/8-F(1,100))*F(97,100)*F(99,100)**2
m,n=12000,88000
c=F(82,100)
assert m+n==100000 and s>c+F(1,10)
assert sum(F(15**j,factorial(j)) for j in range(36))>3000000
risk=F(4,n)*(1/s**2+12/(m*c**4))+F(1,72)*(4/(m*c*c)+F(1,3000000))
lower=4/(100000*D2/(1-D2/72)+288*10)
print("even weight lower",b,"gain lower",s,"discard squared upper",D2)
print("risk upper",risk,"risk lower",lower)
assert risk<F(62,10**6)<F(71,10**6)<lower
