"""Dimensionless sufficient controls and conditional risk."""
from fractions import Fraction as F
eta=F(49,50)
gamma=F(1,200)
delay=F(1,2)
floor=1-gamma*(1+delay)-eta
assert floor>F(11,100)**2
assert F(5,4)/F(11,100)<12
assert F(625)/F(11,100)+6*(144+gamma)<6600
assert 12+F(6600,1000)<19
D=F(9237220427,12800000000)
s0=1-F(272,1000)**2/2
s=(eta*s0-(1-eta)*D)*F(99,100)
m,n=12000,88000
c=F(81,100)
assert s>c+F(1,10)
risk=F(4,n)*(1/s**2+12/(m*c**4))+F(1,72)*(4/(m*c*c)+F(1,3000000))
print("terminal survival floor",floor,"joint gain lower",s,"risk upper",risk)
assert risk<F(62,10**6)
