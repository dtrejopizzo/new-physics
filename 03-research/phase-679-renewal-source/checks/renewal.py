from fractions import Fraction as F
from math import factorial
B=2496
N=B*39
m=F(1,3)-F(1,2*B)
r=F(3,20)
c=19*(7-r*r)*m
assert c/3>14
assert (14-1)**2<4*c
def tail(h):
    return sum(factorial(160)//factorial(j)//factorial(160-j)*h**j*(1-h)**(160-j) for j in range(80,161))
print('false pass upper millionths',-(-tail(F(1,3))*10**6//1))
print('miss upper millionths',-(-(1-tail(F(3,5)))*10**6//1))
t=F(817,1000)
L=1/(1/r**2+40*B*7*(1+r*r/F(3,5))/(2*62**2))
for k in (0,1):
    z=F(1,12)
    def U(u):
        s=3*z/(2+z)+6*(u-z)/(2+z)**2+F(1,B)
        return (1+r*r)/N+2*t*t*(F(819,2)+F(315,2)*s+k)/N+2*(1-t)**2*r*r*(1-2*u)
    print('k',k,'risk ratio ceiling /10000',-(-10000*max(U(0),U(F(1,4)))/L//1))
for h,w in [(F(1,10),F(1)),(F(1,10),F(1,2)),(F(1,3),F(1))]:
    q=(1-h)*w
    low=2*(1/(1-q)-1/(N*(1-q)**2))-F(19,2)
    high=2/(1-q)-F(19,2)
    print(h,w,'sign',1 if low>0 else -1 if high<0 else 0)
