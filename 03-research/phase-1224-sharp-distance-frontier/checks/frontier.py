"""Exact rational brackets for the radical and clipping constants."""
from fractions import Fraction as F
from math import factorial
r,s=F(14142,10000),F(14143,10000)
assert r*r<2<s*s
a,A=(2+r)/10,(2+s)/10
b,B=(4+r)/40,(4+s)/40
h,H=(a+4*b)/6,(A+4*B)/6
g,G=(a+b)/2,(A+B)/2
c=g-(A-g)**2/(g-H)
C=G-(a-G)**2/(G-h)
assert (A+4*B)/10<c<C<b<B<h<H<g<G<a
y=(a-H)/(2*A-h-c)
Y=(A-h)/(2*a-H-C)
assert 0<y<Y<F(1,2)
assert F(21,100)<y*y<Y*Y<F(23,100)
assert sum(F(4**n,factorial(n)) for n in range(10))>40
print('First clipping distance strictly between 21/100 and 23/100')
print('Two-sided error below 1/20')
