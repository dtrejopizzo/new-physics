"""Rational integration and order checks. S=2, peak=1, durations dimensionless."""
from fractions import Fraction as F
for h in (F(1,64),F(1,8),F(1),F(2)):
    S=F(2)
    peak=F(1)
    rise=min(h/2,peak/S)
    A=S*rise**2+(h-2*rise)*peak
    B=2*S**2*rise**3/3+(h-2*rise)*peak**2
    if h<=1:
        assert A==S*h*h/4 and B==S*S*h**3/12
    else:
        assert A==peak*h-peak**2/S and B==peak**2*h-4*peak**3/(3*S)
    assert A*A<=h*B
    print('duration',h,'area',A,'integrated rate',B)
# Example uniform lower floor: both reset probabilities >=1/4, remote retention >=1/2.
h=F(1,64)
A=h*h/2
B=h**3/3
# CAR bounds the entire cross term by sqrt(B), including the sea.
assert B<F(1,800)**2 and 2*B+F(1,800)<F(1,64)
print('floor check',2*B+F(1,800),'< 1/64')
