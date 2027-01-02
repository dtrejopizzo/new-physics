"""Outward rational bounds on the single-pole command. tau=S=1."""
from fractions import Fraction as Q
from math import factorial
def logbounds(t):
    x=t/4
    c=sum(x**(2*j)/factorial(2*j) for j in range(12))
    upper=c+2*x**24/factorial(24)
    assert 0<x<=1
    def bounds(y):
        z=(y-1)/(y+1)
        s=2*sum(z**(2*i+1)/(2*i+1) for i in range(20))
        return s,s+2*z**41/(41*(1-z*z))
    return bounds(c)[0],bounds(upper)[1]
for t in (Q(1),Q(1,2),Q(1,4),Q(1,8)):
    a,b=logbounds(t)
    assert 0<a<=b<t/4
    assert a>t*t/32-t**4/3072 and b<t*t/32
    scale=10**12
    print('gap',t,'phase times 10^12 in',int(t*a*scale),int(t*b*scale)+1)
# Exponential moment after switching: exp(a/tau)=(1+x)/2.
for x in (Q(5,4),Q(3),Q(9)):
    y=(1+x)/2
    assert 2*y-1-2*x*y+x*x==0
