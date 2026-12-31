from fractions import Fraction as F
from math import factorial
pi=F(22,7)
area=5*pi/2
R=15
tail=F(R*R,12)
exp_lb=lambda x:sum(x**i/factorial(i) for i in range(100))
eps=F(15,10000)
assert (2*area)**2<eps**2*exp_lb(tail)
assert 4*area<32 and 2*pi*pi<20 and 2*pi<7
N=96000
err=eps+F(2,100)
assert F(707,1000)**2<F(1,2)
assert F(1,2)+F(707,2000)-err>F('.83')
assert exp_lb(2*N*F('.03')**2)>10**50
assert exp_lb(2*N*F('.05')**2)>10**50
risk=4*(F(4,N)+(4*err)**2)
assert risk<F('.03')
assert 4*(F(4,N)+(4*eps)**2)<F('.00032')
print('pulse TV < .0015; absolute mean power integral < 32')
print('96000 trials: product and nominal tails < 1e-50; robust chord risk',risk)
