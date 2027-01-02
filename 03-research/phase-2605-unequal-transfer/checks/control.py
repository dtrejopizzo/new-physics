from fractions import Fraction as F
from math import factorial
assert 2*(F(1,64)+F(4,10000))<F(1,16)
assert 4*(4+2)*F(1,10000)**16<F(1,10000)
for j in range(2,65):
    assert F(factorial(j-1),factorial(j))**2==F(1,j*j)
    assert F(8,32)<1
for k in range(8,512):
    assert F(k,8)-(F(k,2)-1)/2<=-F(k,32)
print('63 scale ratios and 504 lower-tail bounds')
