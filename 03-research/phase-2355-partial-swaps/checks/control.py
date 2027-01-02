from fractions import Fraction as F
from itertools import product
p=F(1,125)
weights=[p**sum(e)*(1-p)**(6-sum(e)) for e in product((0,1),repeat=6)]
assert sum(weights)==1 and weights[0]+weights[-1]==p**6+(1-p)**6
assert F(9,10)*(1-6*F(9,100)**2)>F(85,100)
d=F(999,1000)
assert (1-F(1,100000))*F(3,16)*(d**10*(d*d+F(59,100)**2)/2-F(5,10000))>F(1247,10000)
l=F(175,136)
s=F(45,100)
v=(F(100,288)+F(400,128))/(1290*l*l)
b=F(6,100)*(F(16,1000)+F(5,175))+F(225,100000)+5*F(1,20000)/(F(124,1000)*l)
assert b<F(65,10000)
root=F(2813,100000)
assert ((1-s*F(180,175))*F(4,100))**2+s*s*v<root**2
risk=((root+s*b)**2+F(8,20000)*F(4,100)**2)/(1-F(12,100)**2)
assert risk<F(1,1000)
print("64 patterns; risk upper",risk)
