from fractions import Fraction as F
from math import factorial as fac,isqrt
def lo(x):
    return F(isqrt(int(x*10**24)),10**12)
def atan(q,k):
    return sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(k))
pi=16*atan(5,13)-4*atan(239,6)
assert pi>F(314159,100000)
def edge(n,m):
    if m<0:return 0
    k=(m+n+1)//2
    a=pi*F(fac(2*k),4**k*fac(k))**2/(fac(m)*fac(n))
    return a*F(2,m+n+2)**(m+n+2)*(m+1)**(m+1)*(n+1)**(n+1)
def hi(x):return lo(x)+F(1,10**12)
C=sum(((hi(n*edge(n,n-1))+hi((n+1)*edge(n,n+1)))*hi(F(1,2)))**2/2**(n+1) for n in range(12))
base=sum(F(2*n+1,2**(n+1)) for n in range(12))
x=F(92,100)
d=x
for _ in range(3):
    d=x-F(1,4)/d
    assert d>0
r=F(1,2)
assert x-r-(1-r*r)/(4*d)>0 and 2*r<4*d
fast=base-C*x*x
p=F(99,100)
W=3*p*sum((3*p)**k for k in range(4))/121
register=base-C*W
print('lower ppm',*[int(a*10**6) for a in (fast,register)])
assert fast>F(3,4)
delta=F(21,8000)
assert 2*delta+delta**2+F(56,10000)<F(12,1000)
def risk(j):
    mse=F(1,j)/p+2*(j-1)*F(1,10**6)+4*F(2,10000)**2/p
    raw=F(354577,10**6)+6*(2*mse+F(9,20000))
    assert raw<1 and 23<25*p
    return raw+F(12,1000)
for L in (100,200,250,300,500,700):
    avg=(risk(L)*(20001-L)+3*24+sum(risk(j) for j in range(25,L)))/20000
    print(L,'upper ppm',-int(-avg*10**6//1))
    if L==500: assert avg<register
