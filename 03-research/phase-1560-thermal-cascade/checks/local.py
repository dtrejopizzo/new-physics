from fractions import Fraction as F
from math import factorial
N=100000
r=F(1,10**10)
d=1-(1-r)**2
thermal=1/sum(F(30**k,factorial(k)) for k in range(81))
assert thermal<F(1,10**13)
P=4*N*(10*d/(1-d)+18*thermal)
R=F(43055,10**6)+P
L=F(98307,10**6)-P
def up(x):return -(-x*10**6//1)
print('risk penalty upper, risk upper, oracle floor, reduction floor (millionths)')
print(up(P),up(R),int(L*10**6),int((1-R/L)*10**6))
pi=F(22,7)
x=F(3,50)
assert (8*pi*(pi*x)**7)**2 < 53**2*F(19,100)*r
assert 8/x<134 and 53+134+213==400
tail=F(400,5940)**2
deficit=5*r+18*(tail+thermal)+18*thermal
print('mean net emission lower per slot in millionths',int((5-deficit)*10**6))
assert deficit<F(82,1000)
