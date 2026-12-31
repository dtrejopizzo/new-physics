from fractions import Fraction as F
from math import isqrt
N,m=100000,16000
n=N-m
x,X=F(1,256),F(9,1024)
f=F(16,37)
D=3*f
P=F(57,4*m)
def up(z):
    return F(isqrt(z.numerator*10**44//z.denominator)+1,10**22)
for a in (F(6,1000),F(7,1000)):
    t=a*a
    R=(1+t)/(n*D)
    L=t*x/((x+P)*(R+t*x))
    assert 2*L*X<1 and L*(R+t*(2*X+P))<2*t
    upper=t-2*L*t*x+L*L*(x+P)*(R+t*x)
    overflow=10*N*F(5,6)**221
    upper+=4*t*up(overflow)+t*overflow
    y=F(16,25)*t
    b=3*x*y
    r=F(13,50)*y*y
    assert F(1,4)+F(9,4)*F(1,32)**2+y/(1-y)<F(13,50)
    u=N*(b+r)
    assert u<1
    E2=N*r+u*u/(2*(1-u/3))
    E3=N*y**3/(1-y)+N*N*(b*r+r*r/2)+u**3/(6*(1-u/4))
    z=up(F(3,2)*N*x*f*t)+up(E3)
    lower=t*(1-z*z-z*up(E2))
    print('radius',a,'relative gap ppm floor',(lower-upper)*10**6//lower,'gap 1e-12 floor',(lower-upper)*10**12//1)
    assert upper<lower
