from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(1+isqrt(10**24*x.numerator//x.denominator),10**12)
tau=F(2,1000)
q=F(897,1000)
r=F(59,100)
assert 2*F(65,100)**2/(1+F(65,100)**2)>r
assert F(95,100)*F(945,1000)>q
def delta(n):
    return up(F(4,n))+4*tau
b=up(F(2,9000))+2*tau
g=up(F(2,100000))+2*tau
m=delta(27000)
d=up(F(4,9000))+8*tau+2*(b+F(1,10)*m)
v=[r,r,F(1)]
single=sum(2*((m+g)/(q*x))**2 for x in v)
pair=sum(((d+2*g*x*y)/(q*q*x*y))**2 for x in v for y in v)
tom=(single+pair)/4
phase=16*(delta(9500)/(q*r))**2
total=(up(tom)+up(phase))**2
print('millionth ceilings',*[int(x*10**6)+1 for x in (tom,phase,total)])
loss=F(1,5000)
assert F(22,100)**2<F(5,100)-2*loss
assert F(1,1000)+up(loss**2+(2*loss/F(44,100))**2)<tau
assert total<F(338,1000)
assert 9*9000+2*9500==100000
