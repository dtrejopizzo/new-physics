"""Rational sign, binary report, and scale controls."""
from fractions import Fraction as F
from itertools import product
for a,b in product(range(2),repeat=2):
    p=F(1+a-b,2)
    assert 0<=p<=1 and 2*p-1==a-b
for x,y,r,s in product(range(-3,4),repeat=4):
    # Gaussian integers, exact within binary64 here.
    c=complex(x,y)
    z=complex(r,s)
    def form(a,b):
        return a.conjugate()*z*b+b.conjugate()*z.conjugate()*a
    assert (form(1,c)-form(1,-c))/2==2*(x*r-y*s)
    a=complex(x,y)
    b=complex(r,s)
    assert a*b.conjugate()-a.conjugate()*b==2j*(y*r-x*s)
for n in (2,4,16,64):
    h=F(1,n*n)
    root=F(1,n)
    assert root**2==h and h*h/(h*root)==root
    assert (h*h+h*h)/(2*h*root)==root
    print('width',h,'two scale',root,'one scale',h*root,'relative error factor',root)
