from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(60))
n=30000
d=F(1,100000)
assert (F(4,1000)-d)**2>d
u=64*F(10,17820)
assert u<F(416,1000) and (F(416,1000)-u)**2>4*u
assert 10*tail(F(9))+8*tail(n*F(85,100)*F(14,100)**2/50)<F(2,1000)
assert F(2,64)*(F(70001,70000)**6-1)<F(3,10**6)
assert n*(n-1)//2*(F(3,5)*F(4,10**6))**2+tail(n*F(11,100)**2/50)<F(4,1000)
print('30000 runs, false rejection < .002, design miss < .004')
