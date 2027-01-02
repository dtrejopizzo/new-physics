from fractions import Fraction as F
from math import factorial
c=F(16,25)
d=F(64*10,200**2)
r=F(171,1000)
assert c*d/((1-d)*(1-c))<r*r
assert 1-r*r>F(985,1000)**2
freq=F(4,5)*(9+F(4,200))/(1-d)+F(6,5)*(4+F(12*22,7*200))
assert freq<13
assert sum(F(8**j,factorial(j)) for j in range(21))>2500
eps=F(94,10000)
assert F(36*10,200**2)+F(1,2500)<=eps
root=F(138,1000)
assert root*root>2*eps
C=F(1,2)-eps-F(3,100)-F(1015,1000)*r*root
assert C>F(43,100)
gain=4*c*c*(1-c)*F(43,100)/3*F(995,1000)**2
assert gain>F(83,1000)
print('frequency upper / W',freq,'imaginary magnitude lower',C,'gain lower / D',gain)
