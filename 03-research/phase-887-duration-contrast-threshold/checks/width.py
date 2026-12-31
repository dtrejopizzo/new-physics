from fractions import Fraction as F
from math import factorial

N = 100000
length_squared = F(1, 36*N)
B = F(3, 4)
assert length_squared < F(1, 9)
assert B**2 * (F(1, 16)-length_squared/4) > F(18749, 100000)**2
assert 1/(4*N*length_squared) == 9
lower = sum(F(9**k, factorial(k)) for k in range(31))
assert F(17, 6)**2 > 8
assert B*F(17, 6)/lower < F(27, 100000)
print('N', N, 'squared lobe width', length_squared)
print('resonant > 18749/100000, detuned < 27/100000')
