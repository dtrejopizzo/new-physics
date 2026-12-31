from fractions import Fraction as F
from itertools import product
classes=set()
for ns in product((-1,0,1),repeat=6):
    q=tuple(sum(ns[i:i+2]) for i in (0,2,4))
    if sum(q) or not any(q):
        continue
    marked=tuple(3 if not a and ns[2*i]!=0 else a for i,a in enumerate(q))
    classes.add(min(tuple(3 if x==3 else sign*x for x in order) for order in (marked,marked[::-1]) for sign in (-1,1)))
assert len(classes)==10
print('character orbits',len(classes))
for i in range(1,50):
    b=F(i,100)
    A=1-2*b*b
    u=b/A
    w=A/(1+A)
    v=(u*u-1)/(1+A)
    L=u*u-v
    assert w*u-(1-w)*b==w-(1-w)*A==0
    assert 0<u<1 and v<0
    for x,U in ((1,u),(-b,F(1))):
        h=2*x*x-1
        assert U*x==u*h and U*U==L+v*h
        assert 2*h*(u-v/u)*h>0
    assert -b!=b*b and -b!=u*b*b
print('rational erasing laws and derivative sign pairs',49)
