"""Rational upper bounds in aperture units."""
from fractions import Fraction as F
pi=F(22,7)
W=F(3,2)
assert F(2,5)*F(16,3)<W**2
assert W*2*pi<10 and W*8*pi*pi<120
R=F(9,4)
assert R**2>5
C=W*R
B=10*R+W**3*R**3/2
H=120*R+F(3,2)*W**2*10*R**3+F(3,4)*W**5*R**5
assert C+B/100<4 and B+H/100<60
noise=F(633,100000)
assert noise**2>F(4,100000)
risk=(noise+4*F(1,10000))/(2*F(4,5)**2*F(3,5))
assert risk<F(88,10000)
print("drive < 4, slew < 60, risk upper bound",risk)
