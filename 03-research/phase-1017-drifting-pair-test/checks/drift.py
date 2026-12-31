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
d=F(2,100)
c=F(985,1000)
assert F(1415,1000)**2>2
assert (2*d+F(1415,1000)*t/V)**2<1-c*c
var=2*hi**2
expgt(m*t*t/(2*(var+3*t/3)),2500)
assert 2*var/m<F(127,10000)**2
assert 2*(d+F(127,10000)/V)<F(103,1000)
z=F(105,1000)
assert 2*F(15,100)**2<=z-F(6,100)
assert (V*c-(1-lo)**2)/2>z+F(6,100)
expgt(n*F(6,100)**2/2,3000)
def J(x,y,w):
    return ((x*y)**2+r*r-2*r*x*y*w)/((1+x*x)*(1+y*y)*(1+r*r))
A=(a*a+r*r)/((1+a*a)*(1+r*r))
l=F(14,1000)
B=J(a,a,1)/(1+l/F(36,100)) +2*J(a,b,c)/(1-l/F(24,100))-J(b,b,c)/(1-l/F(16,100))
L=A/(1-l/F(24,100))
assert lo*B>L
h=l*(lo**2*B-2*lo*L)
expgt(N*h,2400)
assert F(4,2500)+F(1,3000)+F(40,2400)<F(19,1000)
print("pilot, parity, local",m,n,N)
print("Bell h lower",h,"null error <= 1/40, miss < 19/1000")
