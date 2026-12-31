from fractions import Fraction as F
from math import isqrt
def root(x):
    return F(isqrt(x.numerator*10**16//x.denominator)+1,10**8)
pi=F(22,7)
g=F(16,15)
L=256
M2=F(5,4)
lo,hi=F(1,4),F(285,1000)
alpha=F(2,100)
assert hi*(2+root(2+2*alpha))<1
q=2*lo**2/g**2
Q=2*hi**2/g**2
sig=F(2,100)
tau=F(1,10)
s=2*F(314,100)/3-(2*pi)**3*tau**2/20-2*pi/L**2
for m in (10000,15000,20000):
    n=50000-m
    assert 2*(m+n)==100000
    gain=root((Q*(1+alpha)/m+Q**2*alpha**2)/q**2)
    shift=(root(Q*(1+alpha)/m)/q+Q/q*(alpha**2/2+pi**2*sig**2/3)+2*pi*tau/3*gain)/s
    perturb=gain+(1+gain)*alpha+2*pi*shift+2*pi**2*sig**2
    for R in (8,10,12):
        count=sum((3 if i==1 else 2)*(1+2*(R//i)) for i in range(1,R+1))
        var=(3+alpha)*g/(2*lo**2)*count/n*(1+gain)**2
        risk=root(var+(1+M2)**2/(R+1)**2+(root(8*M2/L**2)+perturb)**2)+M2/(R+1)**2
        print(m,R,int(gain*10**6)+1,int(shift*10**6)+1,int(risk*10**6)+1)
        if m==15000 and R==8:
            assert risk<F(455,1000)
            assert 2*risk**2<F(65,100)**2
