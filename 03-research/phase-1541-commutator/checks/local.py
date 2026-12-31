from fractions import Fraction as F
from math import factorial
p=F(31416,10000)
q=F(31415,10000)
def at(x,n):
    return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n+1))
assert q<16*at(F(1,5),15)-4*at(F(1,239),4)
assert p>16*at(F(1,5),14)-4*at(F(1,239),5)
I=sum((-1)**(k+1)*p**(2*k)/(2*k*factorial(2*k)) for k in range(1,8))
saving=F(1,12)-F(1,480)
bound=2*(I-saving)/q
assert bound<1
print('slew multiplier upper in millionths',-((-bound*10**6)//1))
