from fractions import Fraction as F
from math import isqrt
N,m=100000,16000
n=N-m
x,X=F(1,256),F(9,1024)
s=F(5,2)
D=F(48,37)
P=F(57,4*m)
def up(z):
    return F(isqrt(z.numerator*10**44//z.denominator)+1,10**22)
for a in (F(10,1000),F(14,1000),F(30,1000),F(45,1000)):
    t=a*a
    q=(s+2*a)/(1+s+2*a)
    r=a/(s*s-4*t)
    V=r*r*(2*s*s+4*t)
    I=4*V*q*q/(1+q*q)
    b=6*N*x*q*V
    h=6*N*F(1,32)**2*q*q*r**4*6*(s+2*a)**4
    u=b+h
    assert u<3
    even=(h+u*u/(2*(1-u/3)))/2
    odd=3*N*x*I/2+(b*h+u**3/(6*(1-u/4)))/2
    lower=t*max(0,1-odd-up(even*odd))
    print('radius',a,'risk floor in 1e-9',lower*10**9//1)
    if a==F(3,100):
        assert lower>F(565,10**6)
    if a>F(14,1000):
        continue
    R=(1+t)/(n*D)
    L=t*x/((x+P)*(R+t*x))
    assert 2*L*X<1 and L*(R+t*(2*X+P))<2*t
    upper=t-2*L*t*x+L*L*(x+P)*(R+t*x)
    overflow=10*N*F(5,6)**221
    upper+=4*t*up(overflow)+t*overflow
    print('upper in 1e-9',upper*10**9//1+1,'relative gap ppm floor',(lower-upper)*10**6//lower)
    assert upper<lower
