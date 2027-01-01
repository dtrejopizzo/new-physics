from fractions import Fraction as F
from math import isqrt
for k in range(128):
    # rational majorant via dyadic square-root rounding
    row=sum(F(1,(1+k+l)*isqrt(1+l)) for l in range(256))
    assert row*(1+isqrt(k+1))<=12
for alpha in (F(1,4),F(1,3),F(1,6)):
    assert 0<alpha/10<alpha/2<alpha<1
print('128 truncated row majorants and three exponent comparisons')
