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
g=up(F(2,27000))+2*tau
m=delta(27000)
d=up(F(16,9000))+16*tau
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
assert 9*9000+2*9500==100000
eta=F(95,100)
for z in (F(1,25),-F(1,25)):
    table={(i,j,t):(1+z*i*j-eta*z*i*t/(1-eta))/8 for i in (-1,1) for j in (-1,1) for t in (-1,1)}
    assert min(table.values())>0 and sum(table.values())==1
    assert sum(v*i*j for (i,j,t),v in table.items())==z
    assert sum(v*i*(eta*j+(1-eta)*t) for (i,j,t),v in table.items())==0
    assert sum(v*t for (i,j,t),v in table.items())==0
assert total<F(334,1000)
