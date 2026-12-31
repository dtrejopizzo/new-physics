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
L=(1+1/(1-F(25,56)**2))/28
lo=4/(24+N*L/exp(F(32,10))[0])
u=d**16/(factorial(16)*exp(d)[0]*(1-d/17))
hi=(F(112,N)+(d*F(22,7)/4096+2*(d*d/1000+u))**2)*exp(F(192,100))[1]
print('millionths: unmarked lower',int(lo*10**6),'finite marked upper',1+int(hi*10**6))
assert lo>F(113,10000) and hi<F(97,10000)
