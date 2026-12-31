from fractions import Fraction as F
from math import factorial
A=F(1,8)
# lower bound on the parallel to serial cosine coefficient ratio
ratio=(1-A*A)**2*(1+F(1,32))**4
assert ratio>F(109,100) and ratio**2>F(119,100)
print('contrast ratio lower ppm',int(10**6*ratio))
print('binary harmonic score ratio lower ppm',int(10**6*ratio**2))
# triangular pulse Laplace transform ratio via x=exp(-1/2)
for j in range(1,101):
    x=F(j,101)
    L1=(2*(1-x))**2
    L2=(1-x*x)**2
    assert L2**2/(x*x*L1**2)==(1+x)**4/(16*x*x)
# exact moment of minimum of four rate-nu clocks in scaled time
assert F(factorial(2),4**2)==F(1,8)
assert F(factorial(4),4**4*4)==F(3,128)
# No-cut odd probability lower coefficient for kappa=nu and gamma<=nu
assert (1-A*A)>F(9,10)
print('100 transform checks and first-event moments OK')
