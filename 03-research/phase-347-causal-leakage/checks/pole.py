"""Rational aperture, residual and gate checks."""
from fractions import Fraction as F
from math import factorial
def atan(x,n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
# atan(1/2)+atan(1/3)=pi/4 by angle addition.
lo,hi=[4*sum(atan(F(1,j),n) for j in (2,3)) for n in (8,9)]
assert F('3.14')<lo<hi<F('3.142')
pole=3
gain=lambda x: F(9)/(9+x*x)
assert gain(F(17,2)*lo)*1000<13<gain(8*hi)*1000
d,n=8,50000
lam=F(1,16)/F('1.01161')
k=F('.005622')
a=F('.0633')
L,U=F('.99'),F('1.01')
v,V=F('.0099')/d,F('.0101')/d
R=F('.03')/d
C=508
assert R<=3*V and a*R<1 and a*(1-a*R)*L**2>lam
c=a*v/2*(1-a*R/4)
assert n*(lam*k+d*c)-13*lam>a*C
e=C-n*d*(V+V*V/(2*(1-V)))/2-225*U**2/(1-V)
assert e>20
assert sum(F(20**i,factorial(i)) for i in range(80))>10**8
print('minimum taps 8, residual below 13 at 1000')
print('reads',n*d,'threshold',C,'overflow exponent above',int(e))
