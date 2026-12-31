from fractions import Fraction as F
from math import isqrt
N=100000
m=16000
n=N-m
x=F(1,256)
X=F(9,1024)
f=F(16,37)
D=3*f
P=F(57,4*m)
a=F(1,2000)
t=a*a
R=(1+t)/(n*D)
L=t*x/((x+P)*(R+t*x))
assert 2*L*X<1
assert L*(R+t*(2*X+P))<2*t
upper=t-2*L*t*x+L*L*(x+P)*(R+t*x)
y=F(16,25)*t
b=3*x*y
r=y*y/(1-y)
u=N*(b+r)
assert u<1
E2=N*r+u*u/(2*(1-u))
E3=N*y*r+N*N*(b*r+r*r/2)+u**3/(6*(1-u))
d=F(1,125)
def up(z):
    return F(isqrt(z.numerator*10**40//z.denominator)+1,10**20)
J=((up(2*N*x*f*t)+up(E3))**2+E2/(4*d))/(1-d)
lower=t*(1-J)
assert upper<t*(1-346*t)<t*(1-344*t)<lower
print('joint reduction coefficient floor', (t-upper)*1000//t**2)
print('reference-first reduction coefficient ceiling',J*1000//t+1)
print('gap in units of 1e-15 exceeds', (lower-upper)*10**15//1)
oracle=((up(3*N*x*f*t)+up(E3))**2+E2/(4*d))/(1-d)
assert oracle<F(1,1000)
print('informed coherent fractional risk reduction ceiling ppm',oracle*10**6//1+1)
