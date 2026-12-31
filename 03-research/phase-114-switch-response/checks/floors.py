"""Simultaneous bounds for a dimensionless two-port register."""
from fractions import Fraction as F
from math import factorial
lam,gamma=F(98,100),F(5,1000)
assert 1-gamma-lam>F(1,1)/F(82,10)**2
assert F(82,10)*2<17
assert F(82,10)*57+17*(289+gamma)/2<3000
assert sum(F(16**j,factorial(j)) for j in range(20))>10**6
tail=1/(6*9*2**3*F(15,16)**2)+F(1,10**6)
d=F(8,100)
read=F(996,1000)
branch=(lam*(1-2*tail)*(1-d*d/4)-(1-lam))*read**2
gain=F(95,100)*(1-F(18,100)**2/2)*read**3
print("branch lower",branch,"real gain lower",gain)
assert branch>F(94,100) and gain>F(9,10)
