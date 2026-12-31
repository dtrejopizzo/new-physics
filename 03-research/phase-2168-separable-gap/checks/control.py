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
lo,hi=F(65,100),F(68,100)
assert 1-hi>2*R
S=F(1,2)+2*u*(1-e)/e+F(1,2)*F(6,100)**2
T=(1-lo)*S+F(4,3)*hi*(1-e)/(2*e)
A=1-lo/3
den=2*q*q*e*l*u*lo
sp=root(1/(8*e*e))
sk=1/q
sz=root(q*q*(1+hi)/4)
ss=(sz+F(1,5)*q*q*e*(sk/2+F(12,100)*hi*sp))/den
sg=F(34,100)*sp+u*u*F(50,49)*ss
m=3000
for eps in (F(0),F(1,20),F(1,10)):
    d=F(2,3)
    rad=R
    def j(v,f):
        return 1/v+eps**2/(v*v*(v-eps))+4*f*rad**2/(9*(v-eps)*((v-eps)**2-4*f*rad**2))
    I=q*q*j(d,1)
    Z=q*q*(j(d,1)+j(F(13,15),F(1,3)))/2
    prior=14/(rad*rad*n)
    lower=2*(2/(I/2+prior)+1/(Z+prior))
    print('separable',eps,'floor',int(lower*10000))
for lo0,hi0,err in [(lo,hi,F(0)),(F(68,100),F(69,100),F(1,1000))]:
    den=2*q*q*e*l*u*lo0
    sz=root(q*q*(1+hi0+err)/4)
    ss=(sz+55*q*q*err/2+F(1,5)*q*q*e*((sk+55*err)/2+F(12,100)*hi0*sp))/den
    sg=F(34,100)*sp+u*u*F(50,49)*ss
    T0=(1-lo0+err)*S+F(4,3)*hi0*(1-e)/(2*e)
    A0=1-lo0/3+err
    full=F(N,N-2*m)*2*(A0+2*T0/G**2)/q**2+F(N,m)*R*R*sg**2/G**2
    print('paired',lo0,hi0,err,'ceil',int(full*10000)+1)
    assert full < (F(68194,10000) if err==0 else lower)
rate=q*q*(l*e)**2
assert rate>F(19,100)
assert 2*(n-m)*(rate-F(2500,n-m))**2>60
assert 2*2500*F(1,10)**2==50
assert (1+3*lo-3*F(1,1000))/4>F(7,10)
print('witness count and frequency exponents exceed 60 and reach 50')
