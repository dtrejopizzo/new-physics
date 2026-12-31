"""Matrix damping and post-pulse loss certificate in aperture units."""
from fractions import Fraction as F
from math import factorial
lam=F(99,100)
g=F(1,400)
assert 1-lam-g>F(1,144)
assert 12*57+24*(24**2+g)/2<7600
assert 24+F(7600,1000)<32
assert sum(F(16**j,factorial(j)) for j in range(20))>10**6
tail=1/(6*9*2**3*F(15,16)**2)+F(1,10**6)
eta=F(99,100)
read=F(996,1000)
branch=(lam*(1-2*tail)*(1-F(8,100)**2/4)-(1-lam)-2*g)*eta*read**2
gain=F(95,100)*(eta*(1-F(18,100)**2/2)-(1-eta))*read**3
print("uniform branch lower",branch,"real gain lower",gain)
assert branch>F(94,100) and gain>F(9,10)
