from fractions import Fraction as F
from math import isqrt

def up(x):
    n = 10**14
    return F(isqrt(int(x*n*n))+1,n)

def tail(p):
    q=F(105,1000)
    r=q*(1-p)/(p*(1-q))
    return ((1-p+p*r)**200/r**21)**200

def ppm(x):
    return int(10**6*x)+1

Q=F('.11')
H=F('.10')
assert tail(Q)<F('.05')
print('pilot type I and miss upper ppm',ppm(tail(Q)),ppm(tail(H)))
d,f=F('.0002'),F('.001')
p=d+(1-d)*(F('.14')+F('.059'))/2
g=F('.099')
assert (1-2*f)*(p-d)>=g and p+d-2*p*d<=H and 2*d*(1-d)<=H
l,z,a=F('.01'),F('.0005'),F('.05')
h=(1-l)**4
m=g*g*h*((1-2*a*a)*(1-16*l*l/(3*h))/up(F(2))-4*z)
assert 0<m<H*H
b=Q*Q*(up(F(1,8))+4*z)
total=ppm(tail(H))
for name,k,c,B in [('G',F('.135'),0,b),('L',F('.20'),F(1,2),0)]:
    u,v=up(1/(1+k*(1-c))),up(1/(1-k*(1+c)))
    assert u<v and u+v>2
    w=up(1+k*B)*(1+H*H*((u+v)/2-1)+m*(u-v)/2)
    assert 0<w<1
    miss=ppm(up(F(20))/(1+80*(1-w))**1000)
    print(name,'miss upper ppm',miss)
    total+=miss
print('joint power lower ppm',10**6-total)
