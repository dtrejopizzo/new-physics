"""Exact counterexample, trace comparison polynomial and diagonal graph constants."""
from fractions import Fraction as F
h=F(8,25)
g=F(4,15)
eta2=2*h
v=sum(w*l*l for w,l in [(F(3,5),F(2,3)),(F(2,5),-1)])
I=v*F(2,5)**2*(F(5,2)+F(5,3))
assert I==F(4,9)>eta2*F(5,9)
assert I/(2*eta2)==F(25,72)
assert v*(F(2,5)+4*F(1,5))==3*g
# A+B - 2*(18/25)AB
a,b,c=F(13,10),F(17,10),-F(4,5)
d=F(36,25)
p,q,r=2*a-d*a*a,(b+c)*(1-d*a),-d*b*c
assert r>0 and q*q<4*p*r and a+c>0 and 1/a>F(18,25)
assert g*F(18,25)/eta2==F(3,10)
assert F(107,100)**2>32*h/9 and F(335,100)**2>F(56,5)
assert (F(107,100)+F(2,3)*F(335,100))**2<11
assert F(4,3)*g-F(4,9)*F(26,75)-F(8,45)==F(16,675)
print('one direction, normalized mean, vacuum-inclusive cost',I,I/(2*eta2),3*g)
print('constant linear quadratic',p,q,r)
print('normalized average loss per partner at least 3/10')
print('diagonal graph margin before errors 16/675')
