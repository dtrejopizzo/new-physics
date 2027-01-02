from fractions import Fraction as F
d=F(999,1000)
a,b=F(59,100),F(61,100)
w=F(3,8)
p=F(12,100)
l=F(175,136)
e=F(5,10000)
t=F(12,10000)
assert F(104,100000)/F(999999,10**6)<F(11,10000)<t-t**3/6
assert 2*(12*t)**2<e and 2*F(11,10000)**12<F(1,10**30)
assert 2*e/d**10<F(2,1000)
assert w*(d**10*(d*d+a*a)/2-e)/2>p
assert F(8,5)*d/(l*(1+b*b+F(2,1000)))>F(89,100)
assert F(19,10)/(l*(d*d+a*a-F(2,1000)))<F(111,100)
score=w*(F(4,5)*d**11*a-F(1,10**30)-F(5,24)*((1+b*b)/2+e))
assert score>p
n=11800
v=F(428,10**6)
assert (1/((n+1)*p)+3/((n+1)*(n+2)*p*p))/l**2<v
assert (1-p)**300<F(1,10**12)
risk=((F(6,10)*F(4,100)+F(4,10)*F(8,1000))**2+F(4,10)**2*v*(F(100,288)+F(400,128)))/(1-p*p)+F(32,10**12)
assert risk<F(1,1000)
print("score lower",score,"risk upper",risk)
