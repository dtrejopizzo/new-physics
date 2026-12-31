from fractions import Fraction as F
from math import prod
M=66660
N=99990
B=404
n=1600
assert M%B==0 and M*3==N*2 and n//2+3*B<2048
def c(k):
    return prod(F(n-i,n+1+i) for i in range(k))
w=F(2,3)
d=F(1,16)
h=F(1,25)
p=F(1,10000)
var=F(n*n,4*(2*n-1))
R=4096
upperEta=F(81,100)
vmax=9*upperEta**2/2+4*upperEta*(2-upperEta)/2
distance=1024-3*B*(1+w)*upperEta**2/2
t=F(1,10)
exponent=t*distance-B*vmax*t*t/(2*(1-5*t/3))-n*t*t/8
assert exponent>=20
tail=2*F(3,8)**20
tv=11*F(1,1000)**2+tail
extraVar=var/(9*B)+tv*(F(1024,3)+B*(1+w))**2/B
bias2=(tv*(F(1024,3)+B+F(n,6))/B)**2
e=2*p
W=((1+c(12))/2-c(6)**2)/c(6)**2
assert W>=((1+c(8))/2-c(4)**2)/c(4)**2
gain=F(1,1000000)
op=(8*gain)**3/(6*(1-2*gain))
pulses=(M//B)*(1213+B*87)*5
gate=4*(pulses//5)*op+4*(M//B)*F(1,10**10)
def q(t):
    return t**2/2
def g(t):
    return (1+w)*q(t)
def cert(lo,hi):
    assert M*q(lo)*h*h/(2*(1-q(lo)))>=24
    base=q(hi)+w*w*hi*(2-hi)/2
    extra=(B-1)*g(hi)**2*W+M*g(hi)**2*e**2-q(lo)*(1-w*w-2*(1+w)*e)
    raw=base*(1+1/c(6)**2)+extraVar+B*g(hi)**2*e**2+max(0,extra)
    upper=(F(101,100)*raw+101*M*bias2)/(M*((1-h)*g(lo))**2)+4*F(3,8)**24+gate
    lower=4/(N*(hi/(2-hi))**2/(1-3*d/2)+20/d**2)
    return upper,lower
pairs=[cert(F(i,10000),F(i+1,10000)) for i in range(7900,8100)]
print('upper ceil / lower floor in 1e-9',int(max(a for a,b in pairs)*10**9)+1,int(min(b for a,b in pairs)*10**9))
print('minimum improvement basis points',int(min(1-a/b for a,b in pairs)*10000))
print('pulses',pulses,'alias upper ppb',int(tail*10**9)+1,'TV upper ppb',int(tv*10**9)+1)
for bits in range(13):
    d0=2**bits
    l=R//d0
    assert (l>=4)==(d0<=n and 6%l!=0)
assert all(100*a<93*b for a,b in pairs)
