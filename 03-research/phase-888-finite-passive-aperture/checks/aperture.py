from fractions import Fraction as F
N = 100000
p = F(70, 100000**3)
assert 64*F(22, 7)/3 < 70
margin = F(24, 100000)
assert margin > 2*N*p
assert (margin-2*N*p)**2 > 8*N*p
assert F(18749, 100000)-margin == F(18725, 100000)
assert F(27, 100000)+margin == F(51, 100000)
print('tail bound', p, 'combined allowance below', margin)
print('resonant > 0.18725, detuned < 0.00051')
