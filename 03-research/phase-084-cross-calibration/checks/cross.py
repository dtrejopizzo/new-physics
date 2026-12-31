"""Rational outward bounds for the 100000-shot two-axis comparison."""
from fractions import Fraction as Q
b = Q(1,12)
r = Q(12,100)
v = Q(99,100)
s = Q(11,600)
assert s*s > Q(1,3000)
assert r*r > 2*b*b
assert 2*(40000+2*3500+2*1500) == 100000
floor = (1+v)/2 - Q(2,100)
upper = (Q(2,40000)+2*(1-v*v)/7000+2*b*b*(s+Q(5,1000))**2)/floor**2
lower = 4/(100000/((1-r)*(2+r))+20/b**2)
print("paired MSE strictly below",upper)
print("passive MSE strictly above",lower)
assert upper < Q(67,10**6) < Q(70,10**6) < lower
assert v/99 == 1-v and Q(1,99) < b
assert Q(1,99**2) > Q(100,10**6)
print("drift minimax lower",Q(1,99**2))
