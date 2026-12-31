"""Rational cover for arbitrary source counts with two discarded modes."""
from fractions import Fraction as F
alpha,beta=F(43,25),F(71,25)
def d(x):
    return x/(alpha+F(39,50)*x)
def E(s):
    return 2/(2+d(F(1))+d(s))
def O(s):
    if s==1:
        return F(0)
    r=s/(1-s)
    z=alpha/r+5/(2+r/beta)
    return z/(1+z)
def loss(t):
    return t/(2*alpha+F(64,25)*t)
def rhs(s):
    return F(2,3)+loss(1-s)-s/200
assert d(F(1))==F(2,5)
assert E(F(0))==rhs(F(0))
assert E(F(1,2))<rhs(F(1,2))
print('convex segment endpoint slack',rhs(F(1,2))-E(F(1,2)))
def cover(l,h,depth=0):
    margin=rhs(h)-(E(l)+min(E(l),O(l)))/2
    if margin>0:
        return 1,depth,margin
    assert depth<20
    m=(l+h)/2
    a,b,c=cover(l,m,depth+1)
    x,y,z=cover(m,h,depth+1)
    return a+x,max(b,y),min(c,z)
n,depth,margin=cover(F(1,2),F(1))
print('closed intervals',n,'maximum depth',depth,'least margin',margin)
assert 2-F(1,3)==F(5*6,18)
surplus=F(31,32*200)-F(64,25*576)
assert surplus>F(1,3000)
print('uniform excess coefficient',surplus)
