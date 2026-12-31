"""Rational enclosures for the unrotated symmetric-score obstruction."""
from fractions import Fraction as F
from math import isqrt

def log_bounds(x):
    t = (x-1)/(x+1)
    assert 0 < t < 1
    n = 64
    low = 2*sum(t**j/j for j in range(1,2*n,2))
    return low,low+2*t**(2*n+1)/((2*n+1)*(1-t*t))

def root_bounds(x):
    scale=10**9
    k=isqrt(x.numerator*scale**2//x.denominator)
    assert F(k,scale)**2<=x<F(k+1,scale)**2
    return F(k,scale),F(k+1,scale)

h=F(-1,5)
assert h*h<1 and (1-h)**2<10
delta=h*h+(1-h)**2*log_bounds(F(10))[1]/9-log_bounds(F(11,2))[0]/9
r=root_bounds(F(1,22))[0]
s=root_bounds(F(10,22))[1]
assert h<r and 1-h>s
error=(r-h)**2+F(2,11)*(1-h-s)**2
assert delta<F(219,1000) and error>F(221,1000)
print('After division by 2/13: curvature drop < 219/1000, unrotated squared score error > 221/1000.')
