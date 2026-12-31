from fractions import Fraction as F
from math import factorial
k=F(94,100)
pi=F(314,100)
def tail(L):
    return 32/(3*pi**2*L**3*(1-F(4,L**2))**2)
eta=F(99,100)*k*(1-tail(4))
assert eta>F(9,10)
assert 4*k/(1-k)<64 and 10*k*F(22,7)**2/(1-k)<44**2
assert sum(F(12)**i/factorial(i) for i in range(27))>100000
noise=4*(k*(tail(12)+F(1,100000))/(1-k)+F(1,1000))
assert noise<F(1,20)
t=F(9,10)
gap=t*t*(2*t-1)/3-(1-t)/3-(1-t)**2/3-(1-t)**3/3
robust=(1-noise)*gap-noise
assert robust>F(12,100)
assert 30000*F(6,100)**2/18>=6
assert sum(F(6)**i/factorial(i) for i in range(6))>100
print('power lower, noise upper, witness lower in millionths',int(eta*10**6),int(noise*10**6)+1,int(robust*10**6))
