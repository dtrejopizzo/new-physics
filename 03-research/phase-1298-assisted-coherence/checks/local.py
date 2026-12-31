from fractions import Fraction as F
from math import factorial,comb
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(80))
u=F(20,2376)
assert u<F(193,1000) and 4*u<(F(193,1000)-u)**2
B=F(10,3)
assert 10*tail(F(9))+8*tail(6000*F(85,100)*F(24,100)**2/(2*B**2))<F(2,1000)
assert comb(6000,2)*(F(2,5)*F(4,10**6))**2+tail(6000*F(1,4)**2/(2*B**2))<F(1,1000)
assert 250+203+240<700
print('6000 shots, joint null ceiling 1/4, false rejection < .002, design miss < .001')
