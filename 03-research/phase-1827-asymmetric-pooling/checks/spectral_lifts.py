"""Exact even-square examples with rational matched projector coordinates."""
from fractions import Fraction as F
# Instead use rational split parameter d, ranks scaled by n.
for k in (2,4,8,16,32,64,128):
    a,b=k,k+1
    n=4*(a*a+b*b)
    y=F(a*a,a*a+b*b)
    delta=F(1,2)-y
    assert n%4==0 and (n*y).denominator==(n*delta).denominator==1
    r=F(a*b,a*a+b*b)
    assert r*r==y*(1-y)
    first=1-2*r
    second=4*delta
    assert 2*delta**2<=first<=4*delta**2
    assert second>=first/delta
    print(n,delta,first,second,second/first)
assert (F(93,125)+F(13,10000))**2 < F(5,9)
