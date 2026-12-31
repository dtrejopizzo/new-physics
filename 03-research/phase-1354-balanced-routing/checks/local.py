from fractions import Fraction as F
from math import factorial
edges=[F(0),F(1,6),F(1,3),F(2,3),F(5,6),F(1)]
zones=[0,1,2,1,0]
def moment(j,k):
    return sum(((b-F(1,2))**(k+1)-(a-F(1,2))**(k+1))/(k+1)
               for a,b,z in zip(edges,edges[1:],zones) if z==j)
for j in range(3):
    assert moment(j,0)==F(1,3) and moment(j,1)==0
v=[moment(j,2) for j in range(3)]
assert v==[F(i,324) for i in (19,7,1)]
assert sum(abs(v[i]-v[i-1]) for i in range(3))/2==F(1,18)
print('second moments',*v)
eta=F(998,1000)
tail=(2*F(22,7))**4/(3*1000**4)
w=F(1,100)
angle=F(1,18)+4*w
s=eta*(1-tail)*(1-w*w/2)**2*F(1999,2000)**4
gain=s**3*(1-angle**2/2)
x=F(9,1024)
eps=9*tail/(1-eta)+F(1,100000)
V=(F(1,9)+2*x*(F(2,3)+F(1,32))/4)/3
t=F(24,10000)
u=t-(1-gain)*x/2-eps
E=66666*u*u/(2*(V+x*x+eps+F(2,3)*u/3))
print('gain ppm floor',gain*10**6//1,'exponent floor',E*1000//1)
assert u>0 and sum(E**i/factorial(i) for i in range(24))>100
