from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(1+isqrt(10**24*x.numerator//x.denominator),10**12)
q=F(897,1000)
v=[F(59,100),F(59,100),F(1)]
tau=F(2,1000)
n=70000
g=up(F(1,10000))+2*tau
m=up(F(3,n))+2*tau
d=up(F(9,n))+4*tau
raw=(sum(2*((m+g)/(q*x))**2 for x in v)+sum(((d+2*g*x*y)/(q*q*x*y))**2 for x in v for y in v))/4
phase=16*(up(F(1,10000))+2*tau)**2/(q*v[0])**2
total=(up(raw)+up(phase))**2
ensemble=(up(F(3,16))+up(total)/2)**2
print('millionth ceilings',*[int(x*10**6)+1 for x in (raw,phase,total,ensemble)])
assert total<F(61,1000) and ensemble<F(31,100)
assert n+3*10000==100000
# single label Bayes lower bound, equal prior on four vertices or center
for j in range(4):
    postmean=[F(1,8)+F(int(i==j),2) for i in range(4)]
    assert sum((x-F(1,4))**2 for x in postmean)==F(3,16)
    assert sum((x-int(i==j))**2 for i,x in enumerate(postmean))==F(3,16)
