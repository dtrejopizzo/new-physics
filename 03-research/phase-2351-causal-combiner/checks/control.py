from fractions import Fraction as F
from math import factorial
W=10**6
assert 2**79<W**4<=2**80
assert F(40+1000,W)/F(999999,W)+F(3,W**4)<F(11,10000)
err=F(42,100000)+(40*F(6001,1000)/W+F(1,1000)*F(12002,W))/F(999999,W)+F(9,W)+F(2,10**8)+F(4,W**8)
assert err<F(69,100000)
d=F(999,1000)
p=F(1,10**5)
a,b=F(59,100),F(61,100)
assert F(3,16)*(d**10*(d*d+a*a)/2-F(5,10000))>F(124,1000)
assert F(124,1000)*(1-p)>F(12,100)
assert F(3,8)*(F(4,5)*d**11*a-F(1,10**30)-F(5,24)*((1+b*b)/2+F(5,10000)))>F(121,1000)
assert 2*p/(F(12,100)*F(175,136))<F(131,W)
assert F(3,2)*F(1,10)*F(4,100)+F(5,2)*F(891,W)<F(823,100000)
assert F(88,100)**300<F(1,10**12)
risk=((F(6,10)*F(4,100)+F(4,10)*F(823,100000))**2+F(4,10)**2*F(428,W)*(F(100,288)+F(400,128)))/(1-F(12,100)**2)+F(32,10**12)
floor=F(4,100)**2*(1-100000*F(8,100)**2*(F(121,10000)**2/8+p/2))
assert risk<F(1,1000) and floor>F(1576,W) and risk<F(64,100)*floor
assert sum(F(12**i,factorial(i)) for i in range(25))>99999
print("tagged upper",risk,"hidden lower",floor)
