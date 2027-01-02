from fractions import Fraction as F
from math import factorial
def exp_lower(x):
    return sum(F(x**i,factorial(i)) for i in range(60))
assert F(86,100)*(1-1/exp_lower(6))-F(2,10**7)>F(85,100)
assert 2/exp_lower(32)<F(9,10**7)**2
assert 64-F(4*8**3,3*64)==F(160,3)
assert 320**2<400**2*(1-1/exp_lower(6))
D=F(14,10**6)
P=12*D/(F(1,4)-D)
def parts(u):
    b=1-u/2
    return b*b/2,u**4/(64*b*b)
def ratio(i):
    a,c=parts(F(i,1000))
    b,_=parts(F(i+1,1000))
    x=b+c
    return (F(99,100)**4*x*x/(x+F(1,25))-P)/(a-c+P)
m=min(ratio(i) for i in range(850,1000))
print('150 intervals',m)
assert m>F(105,100)
