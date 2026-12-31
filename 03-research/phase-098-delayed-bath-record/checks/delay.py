"""Dimensionless rational bounds for the delayed spectator comparison."""
from fractions import Fraction as F
from math import factorial
a,g,k,eta=F(3,4),3,16,F(49,50)
m,n=12000,88000
assert m+n==100000
assert 10*sum(j*j for j in range(1,k+1))<123**2
r=8*a/(9*k*(1-(a/(k+1))**2)**2)
s=1-g*g*a*r/4-(1-eta)*g*a
c=F(78,100)
assert s>c+F(1,10)
assert m*F(1,10)**2/8==15
assert sum(F(15**j,factorial(j)) for j in range(36))>3000000
upper=(F(4,n)+F(1,72)*(F(4,m)+F(1,3000000)*c*c))/c**2
x=g*a*(1-10*a*a/36)/2
D=1-x*x/2+x**4/24
assert D<F(59,100)
lower=4/(100000*D**2/(1-D**2/72)+288*10)
assert upper<F(83,10**6)<F(104,10**6)<lower
print("sine tail upper",r,"gain lower",s)
print("discard overlap upper",D)
print("risks delayed upper",upper,"discard lower",lower)
