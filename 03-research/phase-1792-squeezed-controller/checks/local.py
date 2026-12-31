from fractions import Fraction as F
from math import factorial
pi=F(22,7)
B,r=F(1,10),F(1,100)
v=B*r
K=sum(F(1,n)+F(1,4*(n-1))+F(1,4*(n+1)) for n in (2,3))
assert K==F(65,48)
kmax=K/(16*3)+F(1,80000)
assert kmax<F(3,100)
n=pi**2/(4*B)
out=n*(1+(4*kmax*B)**2)
occ=n+(r+1/r-2)/4
assert occ<50 and out<25
eps=F(8,100000)
assert (pi**2+v)*F(1,40000)**2<eps**2
D=F(9938,10000)-2*eps
x=out/99
ex=1+x+x*x/(2*(1-x/3))
V=F(991,1000)
assert (1-v)*(1-(1-D**2)*ex)>V**2
def low(y):return sum(y**i/factorial(i) for i in range(32))
assert low(F(60**2,620))>100
mean=50000*(1-F(999,1000)*F(1999,2000)*(1-v/2-F(1,1000)))
assert low((251-mean)**2/(251+mean))>10000
assert 4*pi*pi*B<4 and 4*pi**4*B<49
print('occupation upper ppm',-int(-occ*10**6//1))
print('residual',eps,'uniform error',1-V+4*eps)
