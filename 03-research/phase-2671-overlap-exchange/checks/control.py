"""Rational tail, stochastic correction and low-action margins."""
from fractions import Fraction as F
for h,r in [(1,F(8,10000000)),(2,F(1,400000))]:
    k2=4*2*64*F(h,256)**2/(510**2-64)**2
    assert 2*h*k2<r and 5*h*k2 < r*r
eta=F(4,5)
e=F(16,50000)
d=F(2,50000)
s=F(1,2)-F(1,48)
assert s>F(479,1000)
slack=F(1,100)
b=(F(16,100)+2*e)/((1-slack)*(eta*s-2*d))
assert 2*b<F(94,100) and b*(F(91,300)+e)<F(13,100)-e
small=(e/(1-slack)+b*d)/(eta*s)
assert 2*small<F(6,100)
r=F(8,10000000)
# four word errors at most 4r, derivative errors at most 9r
inv=2*eta*s-4*d-36*r
corr=36*r/(inv*F(6,100))
assert 16*r+F(101,100)*corr<slack*F(129,1000)
print('kernel correction below 0.00129')
assert F(291,10000)**2/F(1598,1000)**2+F(9,100)*(F(1,100000))**3<F(183,10000)**2
x=F(1,200)
assert (9*x+d)/(F(19,300)-e-4*x)<(F(16,100)-e)/(F(13,100)+e)
assert F(8,5)-4*d-36*F(1,400000)>F(1598,1000)
print('action 0.005 excluded, 0.25 sufficient')
print('two-unit overlap RMS below 0.0183')
