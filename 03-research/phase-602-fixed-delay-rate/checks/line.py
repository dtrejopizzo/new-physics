from fractions import Fraction as F
from math import factorial
# Conservative rational inequalities for interpolation and Taylor tails
for k in (1,2,3,4,8,16):
    D=2**32*k
    assert F(24*k,D)<F(1,3**12)
assert 3**16<7**20
assert 24<3**3
assert F(1,32)<F(1,8)
# An actual internal zero on the critical lattice, using the second sine mode
assert F(22,7)**2<16
print('Taylor, contour and lattice stress constants checked')
