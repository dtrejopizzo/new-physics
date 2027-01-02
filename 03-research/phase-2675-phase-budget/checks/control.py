"""Rational spectral median and inverse risk margins."""
from fractions import Fraction as F
from itertools import product
for levels in product(range(-2,3),repeat=4):
    a,b,c,d=sorted(levels)
    def cost(x):return sum(abs(y-x) for y in levels)
    assert cost(b)==cost(c)==min(cost(x) for x in levels)
    assert cost(b)==d+c-b-a
N=100000
eps=F(1,10**10)
b=F(3,10)
r=F(46,1000)
need=(F(9,4)/r**2-9/(2*b*b))*(1-eps)/96
assert need>F(105,10)
assert need>N*F(102,10000)**2
assert 2*need>21
assert F(9,4)/(9/(2*b*b)+96*N*F(1,200)**2/(1-eps))>F(88,1000)**2
print('625 spectral tuples checked')
print('necessary squared budget > 10.5, absolute budget > 21, RMS action > 0.0102')
