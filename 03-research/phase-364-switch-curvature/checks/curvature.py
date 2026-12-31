from fractions import Fraction as F
from math import factorial
# L1 difference of normalized degree 4 and 5 densities
x=F(5,6)
diff=2*(x**5-x**6)
assert diff<F(1,7)
# Step perturbation and linear ramp perturbation: squared filtered norms
step=F(4,2*2*5)
ramp=F(1,6*6*7)
assert step/2==F(1,10)
assert F(10,factorial(5))*diff<F(1,84)
assert 2*ramp*factorial(6)==F(40,7)
assert 2*ramp*factorial(6)*F(7,2)==20
assert 12*F(1,42)<1
assert 12<20
print('density distance',diff,'interior multiplier',diff/12)
print('rail coefficient',2*ramp*factorial(6)*F(7,2))
