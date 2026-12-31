"""Exact piecewise linear endpoints and finite confidence margins."""
from fractions import Fraction as F
from math import comb,factorial
for p in (F(0),F(1,2),F(2,3),F(1)):
    q=1-p
    a,b,r=(p+2*q)/5,p/5,(p-2*q)/5
    c=max(b,abs(r))
    assert a-c==2*min(p,q)/5
    assert (a+c)/2==max(F(1,5),2*q/5)
    for l in (2,3,4):
        assert c+b*comb(l,2)<=c*comb(l+3,3)
print('Axis endpoints and charge inequalities verified')
for survival,threshold,d in [(F(4,5),F(2325,10000),F(7,1000)),(F(81,100),F(234,1000),F(85,10000))]:
    assert threshold-F(2255,10000)>=d
    assert survival*F(3,10)-F(1,2000)-threshold>=d
    print('survival',survival,'exponent',50000*d*d)
assert 50000*d*d>3 and sum(F(3**i,factorial(i)) for i in range(9))>20
