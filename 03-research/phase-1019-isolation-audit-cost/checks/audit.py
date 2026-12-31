from fractions import Fraction as F
from math import factorial
def expgt(x,n):
    assert sum(x**j/factorial(j) for j in range(48))>n
m,n=17000,4500
N=100000-m-n
r=F(38,100)
a,b=F(-11,100),F(55,100)
lo,hi=F(98,100)*F(8,10),F(98,100)*F(84,100)
C=2*r/(1+r*r)
V=C*lo**2
t=F(36,1000)
leak=F(8,100000)
ceiling=2*leak-leak**2
swap=F(4,1000)**2
err=leak+2*swap
t=F(36,1000)
c=F(985,1000)
d=F(2,100)
var=2*hi**2+4*err
assert (2*d+F(1415,1000)*(t+2*err)/V)**2<1-c*c
expgt(m*t*t/(2*(var+t)),2400)
assert 2*var/m<F(128,10000)**2
assert 2*(d+(F(128,10000)+F(1415,1000)*2*err)/V)<F(105,1000)
z=F(106,1000)
assert F(45,1000)+2*err<z-F(6,100)
assert (V*c-(1-lo)**2)/2-2*err>z+F(6,100)
expgt(n*F(6,100)**2/2,3000)
def J(x,y,w):
    return ((x*y)**2+r*r-2*r*x*y*w)/((1+x*x)*(1+y*y)*(1+r*r))
A=(a*a+r*r)/((1+a*a)*(1+r*r))
l=F(14,1000)
B=J(a,a,1)/(1+l/F(36,100)) +2*J(a,b,c)/(1-l/F(24,100))-J(b,b,c)/(1-l/F(16,100))
L=A/(1-l/F(24,100))
assert lo*B>L
h=l*(lo**2*B-2*lo*L)
penalty=l*err*(1/(1+l/F(36,100))+2/(1-l/F(24,100))+1/(1-l/F(16,100)))
s=F(4,5)
k=32
N-=3*k
mu=1-l/F(16,100)
cost=l/s
pflag=F(8,100000)
net=h-penalty-cost*pflag/(mu*(mu-cost))
assert mu>cost
expgt(N*net,1600)
assert F(1,40)+s**k<F(26,1000)
assert F(4,2400)+F(1,3000)+F(40,1600)+3*k*F(1,100000)<F(28,1000)
eps=F(8,100000)
assert F(94,100)**2>100000000*eps**2/2
def passes(j):
    return 100*(12500-1)**j<=3*12500**j
a0,b0=0,50000
while b0-a0>1:
    mid=(a0+b0)//2
    if passes(mid):
        b0=mid
    else:
        a0=mid
assert passes(b0) and not passes(b0-1)
print("erasure audit minimum",b0)
print("pairs",m,n,N,"positive controls",3*k)
print("exponent above",N*net*1000//1,"/1000")
