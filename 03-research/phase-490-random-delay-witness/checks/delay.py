from fractions import Fraction as F
from math import factorial
a=F(196,100)
b=F(205,100)
assert a<2*F(99,100)**2 and 2*F(101,100)**2<b
E=sum(b**j/factorial(j) for j in range(15))
area=(1-2*b/E-1/E**2)/(2*b**3)
w=F(1,10)
signal=2*a*a*area/(18*w)
assert signal>F(112,1000)
assert 15000*F(1001,1000)+5*18*F(1,9999)<15017
assert 15017*3+5*3*9*18<50000
loss=50000*(w/10**6/2+F(1,10**7))
floor=(signal-loss)*F(8,10)*F(98,100)
assert floor>F(81,1000)
x=6000*F(4,100)**2/2
assert sum(x**j/factorial(j) for j in range(20))>100
print("ideal contrast and robust mean lower millionths",int(signal*10**6),int(floor*10**6))
print("attempts and per-hypothesis error upper percent",6000,1)
