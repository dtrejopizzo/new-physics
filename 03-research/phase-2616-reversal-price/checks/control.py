from math import isqrt
from fractions import Fraction as Q
S=10**10
def root(x):
    a=isqrt(int(x*S*S))
    return Q(a,S),Q(a+1,S)
def cost(r):
    a,b=root(Q(2))
    c,d=root(4*r-1)
    e,f=root(2*r)
    return (a+(c+1)/f)**2,(b+(d+1)/e)**2
a,b=root(Q(2))
for name,r in [('reversal',Q(196,25)),('standard',Q(49,25))]:
    x,y=cost(r)
    lo,hi=1-y/(2+a)**2,1-x/(2+b)**2
    print(name,'saving in millionths',int(lo*10**6),int(hi*10**6)+1)
eta=Q(4,5)
q=eta**3*(2-eta)/4
t=Q(1,5)
M=Q(25,49)
ratio=16*q*t*t/((1+q)*M)
assert ratio<Q(1,2)
print('fast reset ratio',ratio)
for j in range(101):
    h=Q(j,100)
    assert h/(1+q*h)<=1/(1+q)
    assert h*(1-h)<=Q(1,4)
