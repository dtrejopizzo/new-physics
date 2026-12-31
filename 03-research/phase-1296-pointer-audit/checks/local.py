from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(60))
assert [(i,j) for i in range(-3,4) for j in range(-3,4) if (i-j-6)%13==0]==[(3,-3)]
n=50000
a=64*F(6,30000)
assert a<F(24,100) and 4*a<(F(24,100)-a)**2
assert tail(F(6))+8*tail(n*F(85,100)*F(1,10)**2/50)<F(5,1000)
assert F(30000,10**7)+tail(n*F(11,100)**2/50)<F(1,100)
assert F(69999,70000)**3*F(999,1000)*F(955,1000)>F(95,100)
print('50000 joint shots, false rejection < .005, design miss < .01')
