from fractions import Fraction as F
from math import factorial
def upper(e,L):
    assert sum(F(L**i,factorial(i)) for i in range(42))>1+10/e
    return e*(F(11,10)*(L+2)/6+1+F(1,144))
p=upper(F(16,100000),12)
assert p<F(24,1000)**2
assert 2*(F(24,1000)+p)<F(1,20)
assert upper(F(15,10000),9)<F(1,20)
assert F(11,4)**6<F(10000,15)
lower=4*F(5,6)*F(15,10000)*(6-F(1,24))/(2*F(22,7))
assert lower>F(68,1000)**2
print("safe energy 0.00016, mean count upper",p,"joint distance upper",2*(F(24,1000)+p))
print("energy 0.0015, unassisted upper",upper(F(15,10000),9),"shared electron distance squared lower",lower)
