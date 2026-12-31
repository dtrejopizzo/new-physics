"""Exact bracket at normalized symplectic pairing 1/2."""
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
t=F(687,1000)
slope=F(9543,10000)
def cover(l,r,depth):
    m=(l+r)/2
    g,d=poly(m)
    def gap(x):
        return g+d*(x-m)-1/(1+t*x)-slope*(x-c)
    if min(gap(l),gap(r))>F(3505,10000):
        return 1
    assert depth<20
    return cover(l,m,depth+1)+cover(m,r,depth+1)
print('dual intervals:',cover(F(-1),F(1),0))
a,b=F(-889,1000),F(57,100)
p=(b-c)/(b-a)
primal=p*upper(a)+(1-p)*upper(b)-(root(p*b)+root(-(1-p)*a))**2/(b-a)
assert primal<F(3507,10000)
assert poly(c)[0]-1/(1+c)>F(4319,10000)
print('0.3505 < optimum < 0.3507, single thermal cost > 0.4319')
