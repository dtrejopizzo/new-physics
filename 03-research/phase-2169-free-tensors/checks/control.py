from fractions import Fraction as F
from math import isqrt, factorial
N=40000
n=N//2
R=F(15,100)
e=F(98,100)
q=e*F(99,100)
l=F(47,100)
u=1-l
G=F(494,1000)
def root(x):
    return F(isqrt(x*10**30//1)+1,10**15)
rad=F(12,100)
def j(v,f):
    x=4*rad**2*f/v**2
    return (1+x/9+x*x/18)/v
a=sum(j(v,1) for v in (F(3,10),F(17,30),F(4,5),F(1)))/4
b=sum(j(v,F(1,3)) for v in (F(173,1000),F(2,3)-F(173,1000),F(1),F(1)))/4
assert F(173,1000)**2<4*R**2/3
assert F(55,100)*(1-2*e*l)**2<F(36,10000)
for lo,hi in [(F(65,100),F(68,100)),(F(685,1000),F(695,1000))]:
    print(lo,hi)
    assert 1-hi>2*R
    S=F(1,2)+2*u*(1-e)/e+F(1,2)*F(6,100)**2
    T=(1-lo)*S+F(4,3)*hi*(1-e)/(2*e)
    A=(l*l+u*u)*(1-lo)*F(155,100)**2+(1+hi/3)*(F(45,100)**2+(1-e)*F(22,10))/2
    den=2*q*q*e*l*u*lo
    sp=root(1/(8*e*e))
    sk=1/q
    sz=root(q*q*(1+hi)/4)
    ss=(sz+F(1,5)*q*q*e*(sk/2+F(12,100)*hi*sp))/den
    sg=F(34,100)*sp+u*u*F(50,49)*ss
    for m in (0,3000,5000,6000,7000,8000):
        I=F(n-m,n)*q*q/2
        P=14/(rad*rad*n)
        lower=2*(2/(I*a+P)+1/(I*(a+b)+P))
        upper=F(N,N-2*m)*2*(A+2*T/G**2)/q**2+F(N,m or 1)*R*R*sg**2/G**2+N*R**2*F(18,10000)**2
        print(m,int(lower*10000),int(upper*10000)+1 if m else 'no calibration')
        if m==6000: assert upper<lower
