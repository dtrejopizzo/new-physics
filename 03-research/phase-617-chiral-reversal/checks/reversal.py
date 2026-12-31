from fractions import Fraction as F
from math import factorial
g=128
tail=2*F(9,16)*(1/F(3*g**3)+1/F(6*g**2))
assert tail<F(1,256)**2
assert F(99,100)**2*(F(19,20)*(1-tail))**6/2>F(35,100)
def expbound(x):
    return 1/sum(x**j/factorial(j) for j in range(40))
e=F(3,20)
x=F(6,25)
assert 2*e**2 < (F(9,10)*(x-x**3/6))**2
assert 4*(expbound(F(12500,200))+4*expbound(3750*e**2/8))<F(1,1000)
for f in (F(1,2),F(24,25),F(1)):
    print('signal fraction',f,'shared',f,'unmatched',f*(1-f))
print('tail upper',tail,'four-arm error',2*x)
