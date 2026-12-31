from fractions import Fraction as F
from math import factorial
r=F(1,10)
a=F(636,1000)
b=F(1,5)
s=F(87,1000)
assert 2*s*s<(a*(1-r*r/2)*(b-b**3/6))**2
exponent=20000*s*s/(2*(F(16,5)+5*s/3))
assert exponent>22
assert sum(F(22**j,factorial(j)) for j in range(85))>3*10**9
c=F(569,1000)
assert a*(1-(b+2*r)**2/2)*(1-(2*b)**2/6)>c
risk=F(16,5)/c**2/80000+32*F(1,3*10**9)+8*F(1,10**15)
assert risk<F(124,10**6)
assert 1-F(124,139)>F(1,10)
assert 2*(1-(1-(2*r)**2/2+(2*r)**4/24))>F(39,1000)
print('rough Bernstein exponent > 22')
print('contraction >= 569/1000')
print('risk upper',risk,'< 0.000124')
