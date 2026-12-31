from fractions import Fraction as F

M = 100000
h = F(1, 4*M)
v = F(1, 16)
for d in (1, 2):
    product = (v-h*h/3)/(d*d)
    assert 0 < product < F(1, 4)
    assert d*d*product+h*h/3 == v
assert 2*(2*M)*h == 1 < 2*(2*M+1)*h
score2 = F(9, 16)*(v-h*h/3)
assert F(18749, 100000)**2 < score2 < F(3, 16)**2
print('first positive detuned N', 2*M+1)
print('independent resonant squared cosine mean', score2)
