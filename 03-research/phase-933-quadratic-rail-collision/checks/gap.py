from fractions import Fraction as F
from math import factorial
# pi < 22/7, sqrt(3) < 7/4
assert F(22,7)**2*(2+F(7,4))<38
e=F(4*38,1000)+F(1,100)
assert F(9,10)*(1-2*e*e)**2/8>F(31,100)**2
assert (1+4*F(16,100)**2)/16<F(263,1000)**2
def upper(n,milli):
    x=n*F(milli,1000)**2/2
    return 1/sum(x**j/factorial(j) for j in range(65))
a=upper(5000,75)
b=upper(80000,17)
c=upper(80000,20)
assert max(a,b)<F(1,100000)
assert 8*a+c<F(7,1000000)
print('dispersion, score, separable threshold and both error budgets verified')
