from fractions import Fraction as F
from math import factorial
for i in range(101):
    s=F(i,3200)
    t=F(1,8)
    u=t*(1-s)/(1-7*s/6)
    assert t<=u<F(1,6)
    assert (u-t)/(1+u*u)>=s/100
    assert sum((1-s-s*j)*(1+F(j,6))*u for j in (-1,1))/2==(1-s)*t
    for j in (-1,1):
        c2=F(9,16)*(1+F(j,6))**2*(1+u*u)/(1+t*t)
        assert F(1,4)<=c2<=1
assert F(3,10)*F(4,3)==F(2,5)
# log 2 between 2/3 and 3/4 by integrating the midpoint tangent and endpoint chord of 1/x.
assert (1-F(3,4))/4>F(1,32) and (2*F(2,3)-1)/8>F(1,32)
b=F(1,32)
n=5500
assert sum((n*b/32)**j/factorial(j) for j in range(21))>200
assert n*b//4==42 and 100000-2*n==89000
print('101 mixture balances, defect exponent and two tail coefficients pass')
print('b=1/32, n=5500 per branch, accept <=42, either wrong-side tail <1/200, remaining 89000')
