from fractions import Fraction as F
from math import comb,factorial
# Leibniz multipliers after setting C/(d W) = 1/(4k)
for k in range(1,65):
    m=2*k
    assert sum(F(comb(m,j)*factorial(j),(4*k)**j) for j in range(m+1))<2
# Tent of duration one in physical time with x=2t-1 and height one.
m=lambda j:F(1,j+1)-F(2,j+2)+F(1,j+3)
assert m(0)==F(1,3) and m(2)==F(1,30)
for n in range(1,101):
    h=F(1,n*n)
    assert min(m(0),h*m(2))==h/30
print('Leibniz checks 64; tent Gram eigenvalues 1/3 and h/30 for 100 rational scales')
