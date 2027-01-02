"""Rational finite-budget Fisher and risk comparisons."""
from fractions import Fraction as F
N=100000
pairs=49996
n=22498
assert 2*n+4*1250==pairs and 2*pairs+8==N
factor=F(n,2*pairs)
assert factor*5>F(112,100)
print('paid local ratio exceeds',factor*5)
T=F(1,10)
# P=ln(2)<7/10 since exp(7/10)>2 by its first four terms.
x=F(7,10)
assert 1+x+x*x/2+x**3/6>2
osc=T**3*(F(2,8)+x/96)
assert N*osc**2<F(67,10000)
print('oscillation below',osc,'risk fraction above',1-N*osc**2)
for j in (1,2,4,8,16):
    # Necessary amplitude for half-risk: N delta^2 >= 1/2
    assert N*(osc/j**3)**2<F(1,2)
assert 8**2*N*osc**2<F(1,2)
