"""Exact majorant margins and score thresholds."""
from fractions import Fraction as F
from math import comb, factorial
assert F(1414,1000)**2<2<F(1415,1000)**2
a,b=F(341,1000),F(135,1000)
A,B=F(342,1000),F(136,1000)
h,H=(a+4*b)/6,(A+4*B)/6
g,G=(a+b)/2,(A+B)/2
bounds=[h,h/2,b,(a+2*b)/4,(a+4*b)/10]
ratios=[max(F(comb(l,2),comb(k+l+1,3)) for l in range(2,5)) for k in range(5)]
assert ratios==[1,F(3,10),F(6,35),F(3,28),F(1,14)]
assert all(H*ratios[k]<bounds[k] for k in range(1,5))
assert (g-H)*(g-(A+4*B)/10)>(A-b)**2/4
print('All five charge sectors and square completion verified')
power=a*(F(98,100)*F(4,5)-F(2,100))-F(1,2000)
threshold=F(2474,10000)
d=F(78,10000)
assert power>F(26,100) and min(power-threshold,threshold-G-F(1,2000))>d
assert 50000*d*d>3 and sum(F(3**k,factorial(k)) for k in range(9))>20
print('Power floor',power,'exponent',50000*d*d)
