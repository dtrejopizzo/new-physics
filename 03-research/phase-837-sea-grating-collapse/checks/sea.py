from fractions import Fraction as F
from math import factorial
assert F(4,3)/F(314,100)/(6000-800*F(22,7)) < F(12,1000)**2
assert 2*5**98*10000 < factorial(98)
c=sum((-1)**j*F(5,2)**(2*j+3)/(factorial(j)*factorial(j+3)) for j in range(10))
assert c>F(364,1000)
lower=c-5*(F(12,1000)+F(1,10000))
assert 2400*lower**2-1>215
assert sum(F(7**j,factorial(j)) for j in range(12))>1000
print('triple amplitude lower bound',lower)
print('relative leakage > 215, risk >= 1 - 10^(-40)')
