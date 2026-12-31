from fractions import Fraction as F
from math import factorial
def exp_lower(x):
    return sum(x**i/factorial(i) for i in range(90))
# T dimensionless (k_B T times duration / hbar)
f=F(1,10**7)
assert exp_lower(F(1620,100))*f>1
d=F(1,10**7)+F(31,10**9) # coarse singular-value error
assert 1-(F('.85')-2*d)<F('.150001')
assert (F('.000123'))**2>F('.150001')*f
assert F('.000000317')+F('.000000064')+F('.000000031')+F('.000000064')<F('.0000005')
nu=3*(F('.000123')+F('.0000005'))**2
err=4*nu+2*(F(1,10**13)+F(31,10**9))
assert err<F('.00000027')
print('upper charge-block error in 1e-12 units',-(-err*10**12//1))
assert f*exp_lower(F(40))>2*10**10
print('dimensionless temperature <= 100; occupation cap 1e-7')
