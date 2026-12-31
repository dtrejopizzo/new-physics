from fractions import Fraction as F
from math import factorial
def low(x):
    return sum(x**j/factorial(j) for j in range(100))
b=F(1,10000)
B=F(9,10)
a=F(4111,1000)
tau=F(2,100000)
assert 10*a*a*tau<F(4,1000)
assert low(F(231,100))>10
assert 1/(1-F(4,1000)*F(231,100))<F(101,100)
assert F(899,1000)*B>F(8,10)
assert B*F(101,100)/F(899,1000)<F(1013,1000)
assert 300**2>=B/b/(1-B)
assert a*a*B/(1-B)<13**2
assert F(1,1)/(1-b)<F(1001,1000)
assert 300*F(1001,1000)*(15000+a**3*b/(2*(1-b)))/100+13*5*17<47000
n=16000
l=F(996,1000)
h=F(1013,1000)
e=F(55,100000)*l
mu=F(66,10)*h
unsafe=(1+(n-1)*e)/low((n-1)*e)+4*F(272,100)**12/(mu-6)*(mu/19)**19
U=F(1,10**6)
r=300*U
t=340*U
w=100*U
A2=F(1,2)/(F(3,100)-4*r/3)
q=F(96,100)*l
edge=n*q*A2*((r**3-(t-w)**3)/(3*r*r)+t+w-r)
flat=n*q*A2*2*w
def left(x):
    return (x/18)**18/low(x-18)
miss=12*left(edge)+2934*left(flat)
timing=2/low(n*q*A2*(200*U)**3/(3*r*r))
for risk in [F(92311,10**6),F(89048,10**6),F(85852,10**6)]:
    total=risk+unsafe+miss+timing+F(14,10**9)
    print(*(int(v*10**6)+1 for v in (unsafe,miss,timing,total)))
    assert total<F(1,10)
