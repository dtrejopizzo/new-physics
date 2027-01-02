from fractions import Fraction as F
from math import factorial
p=F(124,1000)
d=F(999,1000)
l=F(175,136)
assert (1-F(1,10**5))*F(3,16)*(d**10*(d*d+F(59,100)**2)/2-F(5,10000))>p
assert F(136,100)*d/(1+F(61,100)**2+F(2,1000))>F(988,1000)
assert F(136,100)/(d*d+F(59,100)**2-F(2,1000))<F(1012,1000)
assert F(11,10)*F(69,100000)+F(1,10**28)+F(2,10**5)/(F(12,100)*l)<F(9,10000)
k=1290
m=11800*p
x=(m-k)**2/(2*m)
assert sum(x**i/factorial(i) for i in range(26))>20000
v=(F(100,288)+F(400,128))/(k*l*l)
s=F(45,100)
r=F(4,100)
root=F(298,10000)
assert ((1-s*F(800,875))*r)**2+s*s*v<root**2
risk=((root+s*F(321,100000))**2+F(8,20000)*r*r)/(1-F(12,100)**2)
assert risk<F(1,1000)
print("quota exponent",x,"risk upper",risk)
