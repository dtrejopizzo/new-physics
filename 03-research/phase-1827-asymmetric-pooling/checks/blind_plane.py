"""Rational endpoints for the blind-axis bound and trace envelope."""
from fractions import Fraction as F
a=F(43,25)
c=F(39,50)
def blind(q):
    return F(142,5)*(1-q)/(F(142,5)*(1-q)+q)
def mean(q):
    return (blind(q)+1/(1+q/(a+c*q)))/2
def line(t):
    return F(713,1000)-F(3,20)*(t-2)
def high(t):
    return 2/(2+F(4,5)+4/a*(t-2))
def low(t):
    return 2/(2+F(2,5)*t+F(8,1000)*(t-1))
q=F(93,100)
cut=F(201,100)
assert 1/(a+c*q)-F(2,5)>F(8,1000)
assert mean(q)<line(cut)
for t in (0,1):
    assert 1-F(t,6)<line(t)
for t in (1,cut):
    assert low(t)<line(t)
    print("low margin",t,line(t)-low(t))
for t in (cut,4):
    assert high(t)<line(t)
    print("high margin",t,line(t)-high(t))
assert (16/a-4)/(8/a-F(14,5))==F(570,199)
assert mean(F(49,50))<F(5,18)*(4-F(51,25))
print("near plane",mean(F(49,50)),"universal",line(2))
