from fractions import Fraction as F
from math import factorial
r=F(87,100000)
u=F(78,100000)
a=F(95,100)
assert u/a<r*a
loglower=2*(F(1,5)+F(1,375))
exponent=41*loglower-F(40,3)
assert sum(exponent**j/factorial(j) for j in range(20))>25
assert u+F(1,25)*F(22,10000)<r
assert F(175,100000)>2*r
print('conditional upper',u/a,'classical floor',r*a,'certified exponent',exponent)
