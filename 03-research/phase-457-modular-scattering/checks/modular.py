from fractions import Fraction as F
from math import factorial
def upper_exp(x):
    assert 0<=x<65
    return sum(x**i/factorial(i) for i in range(64))+x**64/factorial(64)/(1-x/65)
# Unit box contact: K(t,s)=exp(-(t-s)/2) on 0<s<t<1.
n=1/upper_exp(F(1))
u=F(4,5)
central=n*(1-F(5,8)**2*u**2)-u/F(4)
assert central>0
z=upper_exp(2*F(22,7)**2/u)
lower=central/(1+z)**2
assert lower>F(1,10**24)
print('scaled lower floor times 10^24',int(lower*10**24))
# logistic odds and sign reversal
for x in (F(1,5),F(1),F(7)):
    for y in (F(1,4),F(1),F(8)):
        f=1/(1+x)
        g=1/(1+y)
        assert (1-f)*(1-g)==x*y*f*g
print('nine odds identities passed')
