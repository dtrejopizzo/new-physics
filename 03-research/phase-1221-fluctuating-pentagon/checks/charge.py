"""Exact bounds for the charge lift and the two audit protocols."""
from fractions import Fraction as F
from math import comb, factorial
lo,hi=F(1414,1000),F(1415,1000)
assert lo**2<2<hi**2
a=(2+lo)/10
A=(2+hi)/10
b=(4+lo)/40
B=(4+hi)/40
g=(A+B)/2
assert g<F(239,1000) and a>F(341,1000)
assert (A+2*B)/comb(4,3)<(a+b)/2
assert (A-b)/2+(A+4*B)/comb(5,3)<(a+b)/2
assert (a-F(29,100))/2>F(85,10000)
assert F(91,100)**3>F(3,4)
assert sum(F(3**k,factorial(k)) for k in range(9))>20
for q,e,t,d in [(F(3,4),0,F(2474,10000),F(785,100000)),(F(4,5),F(1,250),F(256,1000),F(8,1000))]:
    cost=F(1,2000)+2*e
    assert t-g-cost>=d and q*a-cost-t>=d
    assert 50000*d*d>3
    print('survival',q,'extra TV',e,'exponent at least',50000*d*d)
