"""Fixed Weyl displacement, W=2. Rational bounds only."""
from fractions import Fraction as F
from math import isqrt
n=64
def poly(x):
    g=d=F(0)
    for i in reversed(range(n)):
        d=d*x*x+2*x*g
        g=g*x*x+F(1,2*i+1)
    return g,d
def upper(x):
    return poly(x)[0]+x**(2*n)/((2*n+1)*(1-x*x))
def root(x):
    return F(isqrt(x.numerator*10**16//x.denominator),10**8)
c=F(1,2)
t=F(679,1000)
slope=F(624,1000)
def cover(l,r,depth):
    m=(l+r)/2
    g,d=poly(m)
    def gap(x):
        return m*m*g+(m*m*d+2*m*g)*(x-m)-x*x/(1+t*x)-slope*(x-c)
    if 8*min(gap(l),gap(r))>F(6989,10000):
        return 1
    assert depth<20
    return cover(l,m,depth+1)+cover(m,r,depth+1)
print('dual intervals:',cover(F(-1),F(1),0))
a,b=F(-933,1000),F(518,1000)
p=(b-c)/(b-a)
v=2*p*(-a)
assert 2*(1-p)*b==1+v
energy=v/(2*b)+(1+v)/(-2*a)-F(1,2)
assert F(70,1000)<energy<F(71,1000)
gain=8*((-a)*root(p*b)+b*root(-(1-p)*a))**2/(b-a)
K=8*(p*a*a*upper(a)+(1-p)*b*b*upper(b))
assert K-gain<F(6992,10000)
assert gain>F(1804,1000)
assert 8*c*c*poly(c)[0]-F(4,3)>F(8638,10000)
print('0.6989 < optimal loss < 0.6992, product loss > 0.8638')
print('trial trace > 1.804, product trace = 4/3, ancillary occupation in (0.070,0.071)')
