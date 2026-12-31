from fractions import Fraction as F
from math import factorial
def exp_low(x):
    return sum(x**j/factorial(j) for j in range(100))
n=16000
e=F(55,100000)
A=F(4111,1000)
A2=F(1,2)/(F(3,100)-F(4,10000))
D=A*F(6,100)-(1-e)/A
r=F(3,10000)
t=F(225,10**6)
w=F(120,10**6)
assert F(6,100)-(1-2*e)/A2<F(1,1000)
assert F(67,100)-11*D-2*A*1720*t*t-F(1,9999)>F(63,100)
assert F(235,10000)**2>e
err=F(7,2)*F(49,100)*(D+2*A*r+8*A*t)+F(235,40000)+e/4+F(1,100)
assert err<F(4,100)
R=F(125,10**6)
mu=n*2*R*15000**2*(R**2/3+F(20,10**6)**2)
assert mu< F(51,10)
unsafe=(1+(n-1)*e)/exp_low((n-1)*e)+20*F(272,100)**12*F(3,10)**17
q=F(96,100)
edge=n*q*A2*((r**3-(t-w)**3)/(3*r*r)+t+w-r)
flat=n*q*A2*2*w
def left(x):
    return (x/16)**16/exp_low(x-16)
u=t+F(50,10**6)
second=n*q*A2*((r**3-(u-w)**3)/(3*r*r)+u+w-r)
miss=4*left(edge)+12*left(second)+1184*left(flat)
timing=2/exp_low(n*q*A2*F(2,10000)**3/(3*r*r))
risk=F(85197,10**6)
for value in [err,unsafe,miss,timing,unsafe+risk,unsafe+risk+miss+timing]:
 print(int(value*10**6)+1)
assert unsafe+risk+miss+timing<F(1,10)
