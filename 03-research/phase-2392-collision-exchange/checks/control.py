from fractions import Fraction as F
from math import factorial
K=10**6
assert F(22,7)**2*(F(30,17)+2)<38 and F(22,7)**2*F(10,17)<6
upper=64/(15000*(1-F(176,K))**2*(1-F(8,100)**2/2)**2)
lower=1-25000*F(88,K)**2
assert upper<F('.0044') and lower>F('.9998')
assert F('2.8')**2<8 and sum(F(50**j,factorial(j)) for j in range(60))>10**18
assert 4*15000+2*10000==80000
print('upper',upper,'lower',lower,'source error < 1e-18')
