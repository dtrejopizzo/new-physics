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
r=Q(196,25)
x,y=cost(r)
h=Q(34275,67081)/Q(25,49)
w,z=cost(r/h)
for label,lo,hi in [('route',1-y/(2+a)**2,1-x/(2+b)**2),('code',1-z/(h*x),1-w/(h*y))]:
    assert 0<lo<hi<1
    print(label,'relative reduction in millionths',int(lo*10**6),int(hi*10**6)+1)
