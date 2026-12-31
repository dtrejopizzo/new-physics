from fractions import Fraction as F
from math import isqrt, factorial
N=40000
n=N//2
R=F(15,100)
e=F(98,100)
q=e*F(99,100)
l=F(47,100)
u=1-l
G=F(498,1000)
def root(x):
    return F(isqrt(x*10**30//1)+1,10**15)
m=2200
lo,hi=F(625,1000),F(70,100)
h=F(65,100)
c=F(665,1000)*e
r0=lo*(1-u)/(1-e*u)/c
r1=hi*(1-l)/(1-e*l)/c
d=max(1-r0,r1-1)
disc=min(2*e*p*(1-e*p) for p in (l,u))
var=u**4*F(17,10)/(2*q*q*c*c*disc)
var*=1+3/(m*disc)
b1=2*u*root(1/(8*e*e))
b2=u*u*d*root(m)
real=F(38,10000)
assert F(1,2)-u*u/50>=G-real and l*l+u*u<=G+real
# Event K=0 bounded by (1-disc)^m
sg2=var+(b1*b1+b2*b2+b1*b2)/25+m*real**2+m*(1-disc)**50
S=F(1,2)+2*u*(1-e)/e+F(1,2)*F(6,100)**2
T=(1-h)*S+F(4,3)*hi*(1-e)/(2*e)
A=((l*l+u*u)*F(155,100)**2-2*l*l*e*(1-e)*F(22,10))*(1-h)+(1+4*hi/3-h)*(F(45,100)**2+(1-e)*F(22,10))/2
assert F(55,100)*(1-2*e*l)**2<F(36,10000)
upper=F(N,N-2*m)*2*(A+2*T/G**2)/q**2+N*R**2*max(sg2/(m*G**2),F(18,10000)**2)
print('upper ceiling millionths',int(upper*10**6)+1,'scaled gamma mse',int(sg2*10**6)+1)
assert lo==(3*h-hi)/2
assert upper<F(578,100)
print('savings ppm floor',int((1-upper/F(578,100))*10**6))
