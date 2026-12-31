from fractions import Fraction as F
from math import factorial
def exp_lower(x):
    return sum(x**j/factorial(j) for j in range(15))
m=40000
q=F(35,10000)
k=100
exponent=(m*q-k)**2/(2*m*q)
assert exp_lower(exponent)>100
error=1-(1-2*q)**2
assert error<F(119,1000)**2
print('accepted dark fraction upper',q,'squared risk upper',error)
for j in (8,32,128):
    # Half-interval symmetry checks for the geometric spectral atom d=1/4.
    t=F(1,3)**(2*j)
    gap=F(1,2)*2*t/(1+t)
    assert gap<=F(1,j)
    print('nodes',j,'atom integration error upper x1e12',-int(-gap*10**12//1))
