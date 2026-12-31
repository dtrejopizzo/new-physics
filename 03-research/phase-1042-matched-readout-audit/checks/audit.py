from fractions import Fraction as F
from math import factorial
m=25000
A=F(3,10)
bias=F(38,1000)
radius=F(3,10)
r=F(16,25)
d=F(4,5)
assert d*d*r*(F(97,100)-F(1,2))**2>A*A
assert 2*F(8,1000)**2<(A*bias)**2
assert F(953,1000)**2<1-radius**2
assert F(2)/(1+F(953,1000))<F(1025,1000)
exponent=m*A*A*(radius-bias)**2/4
assert exponent>38
assert sum(F(38**j,factorial(j)) for j in range(80))>10**16
risk=4*F(1025,1000)*(2/(m*A*A)+bias*bias)+64*F(1,10**16)
assert risk<F(957,100000)
print('arm amplitude >= 3/10, normalized mean error <= 19/500')
print('uniform squared chord risk < 0.00957')
print('exact rational upper bound',risk)
