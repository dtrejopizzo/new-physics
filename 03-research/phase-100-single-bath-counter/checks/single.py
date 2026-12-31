"""Rational bounds for a one-counter delayed protocol."""
from fractions import Fraction as F
from math import factorial
a,g,b0,eta=F(3,4),3,F(63,100),F(49,50)
assert a*(1-10*a*a/36)>b0
tail=a-b0
assert (b0-tail)/a>F(16,25)
delta=F(1,500)
sup=a/b0
der=F(11,7)*a*a/b0
err=F(44,1000)
assert sup**2*2*delta/3<err**2
assert (der+32*sup)/(1-err)<42 and 2/delta<32**2
assert (der+sup/delta)/(1-err)<625
dist=(tail/b0)**4*F(5,4)+err
assert dist<F(46,1000)
s=1-(g*tail/2+2*dist)**2/2-(1+2*dist)*(1-eta)
assert s>F(92,100)
x=g*(2*b0-a)/2
D=1-x*x/2+x**4/24
m,n=12000,88000
c=F(82,100)
assert m+n==100000 and m*(s-c)**2/8>15
assert sum(F(15**j,factorial(j)) for j in range(36))>3000000
upper=F(4,n)*(1/s**2+12/(m*c**4))+F(1,72)*(4/(m*c*c)+F(1,3000000))
lower=4/(100000*D**2/(1-D**2/72)+288*10)
assert upper<F(59,10**6)<F(72,10**6)<lower
print("delayed gain lower",s,"discard gain upper",D)
print("risk upper",upper,"risk lower",lower)
