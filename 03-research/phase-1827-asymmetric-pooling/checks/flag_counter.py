"""Rational certificate for two flags followed by one passive count."""
from fractions import Fraction as F
p=F(2,5)
q=1-p
d=F(1,8)
a,b=2*d,1-2*d
L=(1-d)*(F(1,2)+d)
same=2*p*p*q*q
mixed=2*p*q
A=(same+mixed*q*q)*L/(q*q)
assert A==F(7,16)
assert (same+mixed*F(1,100)+mixed/8)/(q*q)==F(1,2)
assert (same+mixed*q*q)*F(9,16)/(q*q)==F(9,20)
T=(q-p)**2*(1+a*b)/4+(a+b)/4
det=a*b*(p*q)**2
def poly(x):return x*x-T*x+det
lo,hi=F(600787,10**6),F(600788,10**6)
x,y=[(z*q*q-same)/mixed for z in (lo,hi)]
assert T/2<x<y and poly(x)<0<poly(y)
assert lo/A>F(1373,1000)
print('fixed ratio lower',1+(F(1,2)-d)**2*d*d/L**2)
print('adaptive traces',A,lo,hi)
m=5000
width=F(1,5)
upper=4/(m*lo)
lower=4/(m*A/(1-2*width**2)+20/width**2)
assert upper<F(24,25)*lower
assert m*20==100000
print('known loss risk B upper',upper,'A lower',lower)
# Radial envelope valid even for history-dependent designs.
r=F(2,7)
assert r*r>2*width**2
assert 2*(F(1,3)-F(2,10))*width**2<F(11,100)**2
inflation=1+(1/(1-r/3-2*r*r/3)-1)*F(11,100)/r
assert inflation<1/(1-2*width**2)
print('adaptive prior inflation upper',inflation)
