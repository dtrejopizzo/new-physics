from fractions import Fraction as F
from math import factorial
for i in range(1,101):
    s=F(i,100)
    p=s/2
    b=(1-s)/(1+s)
    A=s/(1+s)
    assert -p*b+(1-s)*A/2==0
    assert p*(1+b*b)+(1-s)*A*A==A
    assert p+(1-s)*A/2==A
s=F(98,100)**2
p=s/2
b=(1-s)/(1+s)
A=s/(1+s)
n,h=6250,F(16,100)
R=p*F(78,100)*(1+A)
V=p*(1+A)+2*b*p*p*F(4,5)**2
z=n*h*h*R*R/(2*(1+b)**2)
u=4*V/(n*(1-h)**2*R*R)+8/sum(z**i/factorial(i) for i in range(60))
u+=8*50000*(F(22,7)/(200000-F(3,1000)))**2
print('risk upper ppm',int(u*10**6)+1,'weight',A)
assert u<F(220,100000)
