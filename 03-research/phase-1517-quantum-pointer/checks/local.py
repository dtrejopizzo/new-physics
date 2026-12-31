from fractions import Fraction as F
from math import factorial
def exp(x):
    assert 0<=x<=4
    s=a=F(1)
    for k in range(1,31):
        a*=x/k
        s+=a
    return s,s+a*x/31/(1-x/32)
d=F(272,100)
N=100000
v=1-(F(22,7)/17)**2/2
f=d*d/1000+d**16/(factorial(16)*exp(d)[0]*(1-d/17))
hi=(F(112,N)+4*f*f)*exp(F(64,10)*(1-F(7,10)*v))[1]
L=(1+1/(1-F(25,56)**2))/28
lo=4/(24+N*L/exp(F(32,10))[0])
print('millionths: ideal timing lower',int(lo*10**6),'finite pointer upper',1+int(hi*10**6))
assert lo>F(11383,10**6) and hi<F(1,100)
