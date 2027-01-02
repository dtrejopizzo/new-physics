from fractions import Fraction as F
from math import factorial
d=F(999,1000)
w=F(3,8)
v=F(4,5)
a,b=F(59,100),F(61,100)
l=F(175,136)
n=12500
p=F(12,100)
r=F(4,100)
assert r*r*60*F(22,7)**2<1-p*p
assert (F(6,10)+r*p+F(42,100000))**2+(r+F(42,100000))**2<b*b
assert w*d**10*(d*d+a*a)/4>p
assert 2*v*d/(l*(1+b*b))>F(89,100)
assert 2*F(95,100)/(l*(d*d+a*a))<F(111,100)
assert (1-p)**300<F(1,10**12)
variance=(1/((n+1)*p)+3/((n+1)*(n+2)*p*p))/l**2+F(1,10**12)
assert variance<F(41,100000)
assert F(11,100)*F(3,2)*r+F(5,2)*F(47,100000)<F(8,1000)
risk=((F(6,10)*r+F(4,10)*F(8,1000))**2+F(4,10)**2*F(41,100000)*(F(100,288)+F(400,128)))/(1-p*p)+F(1600000,10**24)
assert risk<F(1,1000)
score=w*(v*d**11*a-F(5,24)*(1+b*b)/2)-F(16,10**24)
assert score>p and F(96,1000)-F(7,96)>F(23,1000)
assert sum((F(100000,8)*F(23,1000)**2)**i/factorial(i) for i in range(12))>500
print("risk upper",risk,"score lower",score)
