from fractions import Fraction as F
from math import comb
def threshold(n,p,budget):
    s=0
    for j in range(n,-1,-1):
        s+=comb(n,j)*p**j*(1000-p)**(n-j)
        if s*10000>budget*1000**n:
            return j+1
    return 0
s=F(16,25)**2*F(9,10)
r=F(4,5)
assert F(801,1000)**32<F(1,1000)
def both(m):
    k=threshold(m,501,20)
    if k>m: return F(0)
    return F(sum(comb(m,i)*comb(m-i,j)*260**(i+j)*480**(m-i-j)
          for i in range(m-k+1) for j in range(m-k+1)),1000**m)
p=[both(m) for m in range(131)]
power=0
for n in range(32,131):
    power+=comb(130,n)*s**n*(1-s)**(130-n)*F(978,1000)**n*sum(
        comb(n,m)*r**m*(1-r)**(n-m)*p[m] for m in range(n+1))
print('availability ppm floored',int(power*10**6))
assert power>F(60,1000)
pi=F(22,7)
d=256
h=2*pi/65536
err=F(638,10**6)
rho=pi*pi/(3*64*30)
v=F(14,4096)
b=F(1,10000)
a=F(7,640)-2*h-b
z=0
for k in range(1,d):
    x=(k*a)**2
    y=1-x/6+x*x/120-x**3/5040
    assert y>0
    z+=y*(1-F(k,d))**2*(1-(k*v)**2/2)
near=a/pi*(1+2*z*(1-2*rho)**2)
far=2*rho+(v*20)**2+F(4,3*d)/F(47,100)
assert 1-h-b>F(47,100)*2+F(1,20)
print('center floor ppm',int(near*10**6))
assert far+err<F(22,1000)
assert ((1-near)/2+err)<F(260,1000)*F(978,1000)
assert power>F(6589,100000) and near>F(494776,1000000)
