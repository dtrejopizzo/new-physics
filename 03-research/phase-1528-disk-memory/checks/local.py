from fractions import Fraction as F
from math import factorial
for i in range(101):
    R=F(i,100)
    beta=min(F(1,4),F(3,8)-R/4)
    assert F(1,2)-beta==max(F(1,4),F(1,8)+R/4)
    for j in range(101):
        a=F(j,100)
        b=1-a
        assert 2*(F(1,8)+(a*a+b*b)/8-R*a*b/2)>=beta
N=100000
h=40500
exponent=F((h-N*F(3,8))**2,2*N)
assert exponent==45
lower=sum(F(45**j,factorial(j)) for j in range(90))
upper=N*(N+1)/lower
assert upper<F(3,10**10)
print('101 radius values; N=100000, 40500 bits, pair distance < 3/10^10')
