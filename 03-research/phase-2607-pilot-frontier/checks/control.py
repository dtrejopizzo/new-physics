from fractions import Fraction as F
from math import factorial
rho=F(1,2**15)
assert 16*rho<1 and rho<F(1,10000)
assert F(128**2+128,64**2)<5
risk=F(2,128)+8*(F(2,10000)+F(1,2**16))
assert risk<F(1,16)
for j in range(2,65):
    ratio=F(factorial(j-1),factorial(j))
    assert ratio**4==F(1,j**4) and ratio**2==F(1,j*j)
print('63 nested scales; risk upper bound',risk)
