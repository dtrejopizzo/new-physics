"""Dimensionless rational checks, with 3 < pi < 22/7."""
from fractions import Fraction as Q
from math import factorial
eta = Q(999,1000)
eps = Q(16,10000)
assert sum(Q(7**j,factorial(j)) for j in range(12))>1000
bound = 4*((10+Q(2,100))*Q(22,7))**2/((1-eta)*(1-eps))
assert bound < 2040**2 and bound < 4200000
assert (2*2040)**2 < 256**3
assert 2040+256*16//2 == 4088
assert 16+Q(4088,600)<23
assert 28+Q(4200000,600**2)<40
v = (eta*(1-eps)*Q(1999,2000)*Q(999,1000))**2*(1-Q(4,100)**2/2)
print("dimensionless slope lower",v)
assert v>Q(99,100)
print("capture peak rate / W <= 256")
print("command action < 40")
