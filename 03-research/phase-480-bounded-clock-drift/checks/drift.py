from fractions import Fraction as F
from math import factorial
def low(x):
    return sum(x**j/factorial(j) for j in range(100))
n=16000
U=F(1,10**6)
d,w,t,r,j=[k*U for k in (15,115,340,300,600)]
A2=F(1,2)/(F(3,100)-4*r/3)
A=F(4111,1000)
assert A*A>A2
e=F(55,100000)
E=e+4*d*A2
assert E<F(4,100)**2
assert F(6,100)-(1-2*E)/A2<F(1,1000)
R=w+d+10*U
mu=n*2*R**3*15000**2/3
assert mu<F(66,10)
unsafe=(1+(n-1)*e)/low((n-1)*e)+4*F(272,100)**13*(F(66,190))**19
a=w-d
edge=n*F(96,100)*A2*((r**3-(t-a)**3)/(3*r*r)+t+a-r)
flat=n*F(96,100)*A2*2*a
def left(x):
    return (x/18)**18/low(x-18)
assert 2*t+1466*20*U==F(3,100)
miss=12*left(edge)+2934*left(flat)
timing=2/low(n*F(96,100)*A2*(200*U)**3/(3*r*r))
D=A*F(6,100)-(1-E)/A
assert F(67,100)-8*D-A*1720*(t+j)**2-F(1,9999)>F(63,100)
nom=F(6,100)*(F(5,65)+158*75*U+F(128,10**9))+F(1,1000)
err=F(7,2)*F(49,100)*(D+A*(8*t-2*r))+F(4,100)/4+E/4+nom
risk=F(85197,10**6)
for v in [err,unsafe,miss,timing,risk+unsafe,risk+unsafe+miss+timing]:
 print(int(v*10**6)+1)
assert err<F(4,100) and risk+unsafe+miss+timing<F(1,10)
