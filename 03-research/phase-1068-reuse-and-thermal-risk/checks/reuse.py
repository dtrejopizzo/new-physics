from fractions import Fraction as F
from math import factorial
# e^8 > 16*30, hence 30*k*exp(-k/2) < 1 above k=16
assert sum(F(8**j,factorial(j)) for j in range(12))>16*30
assert F(10,4)+1<4
assert 1-F(17,20)-F(1,20)-F(1,100)-F(1,25)==F(1,20)
assert F(9,25)-2*F(8,1000)-F(1,100)>F(3,10)
# Conservative sum of two Taylor errors per unit r squared
err=2*(2*F(2**3*3,2)+F(2**2*9,2))
assert err==84
assert err*8<1000
# k >= 4000/delta, eta <= delta/(64*k^2)
assert 1-F(672,4000)-F(16,64)>F(1,2)
print('tail remainder 1/20, summed Taylor constant',err)
print('scaled risk margin above delta/2')
