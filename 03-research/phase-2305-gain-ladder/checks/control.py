from fractions import Fraction as F
assert 100+8*F(3200,10000)**2<200
assert F(3,4)*6-6 < -1-F(1,4)
assert 2+3*2+3==11
assert 2+1+4+3==10
assert 2+9+3==14
for i in range(5,101):
    j=i**2
    assert 16*j-2-2*i-4*j>=j
    assert 2**4<i**2
print('96 dimension and interval checks, energy and Fisher exponents')
