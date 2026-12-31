from fractions import Fraction as F
from math import comb
pi=F(22,7)
h=2*pi/65536
d=256
err=F(638,10**6)
rho=pi*pi/(3*64*30)
v=F(14,4096)
a=F(7,640)-2*h
s=0
for k in range(1,d):
    x=(k*a)**2
    sinc=1-x/6+x*x/120-x**3/5040
    assert sinc>0 and k*v<1
    s+=sinc*(1-F(k,d))**2*(1-(k*v)**2/2)
near=a/pi*(1+2*s*(1-2*rho)**2)
far=2*rho+(v*20)**2+F(4,3*d)/F(22,100)
assert F(1,2)-h>F(22,100)*2+F(1,20)
side=(1+near-far)/2-err
center=1-far-err
print('near far side center ppm floored',*[int(x*10**6) for x in (near,far,side,center)])
assert side>F(732,1000) and center>F(967,1000)
x=(1+2*h)**2
assert 1/(2-x/2+x*x/24-x**3/720)+err<F(651,1000)
def tail(n,k,p):
    return F(sum(comb(n,j)*p**j*(1000-p)**(n-j) for j in range(k,n+1)),1000**n)
def threshold(n,p,budget):
    s=0
    for j in range(n,-1,-1):
        s+=comb(n,j)*p**j*(1000-p)**(n-j)
        if s*10000>budget*1000**n:
            return j+1
    raise AssertionError
survive=F(16,25)**2*F(9,10)
power=0
for n in range(131):
    k=threshold(n,501,24)
    l=threshold(n,651,2)
    if n==48:
        print('thresholds at 48',k,l)
    power+=comb(130,n)*survive**n*(1-survive)**(130-n)*max(0,2*tail(n,k,732)+tail(n,l,967)-2)
print('availability lower ppm floored',int(power*10**6))
assert power>F(248,1000)
# Trim high harmonics. Use original single rounding allowance for PCM3.
a=F(7,640)-h
s=0
for k in range(1,d):
    x=(k*a)**2
    sinc=1-x/6+x*x/120-x**3/5040
    if k<=204:
        s+=sinc*(1-F(k,d))**2*(1-(k*v)**2/2)
trim=a/pi*(1+2*s*(1-2*rho)**2*F(98,100)**2)
print('trimmed central mass ppm floored',int(trim*10**6))
loss=1-(1-F(1,d))**2*(1-v*v/2)*F(98,100)**2*(1-2*rho)**2
assert (1+trim-loss/(1-h))/2-err>F(713,1000)
assert 1-loss/(1-F(708,1000)-h)-err>F(815,1000)
assert all(F(255-k,255)>=F(98,100)*F(256-k,256) for k in range(1,205))
