from fractions import Fraction as F
from math import comb
def H(j):
    return F(8*j*j,27*18**3)/(1-F(j*j,18**2))**2
a,d=[F(94,100)*(H(j)+F(1,10**7))+F(6,100000) for j in (1,2)]
bias=(a+d+a*d)/F(835952,10**6)
b,m=1100,125
f=[comb(2*m,i) for i in range(2*m+1)]
Z=sum(x*x for x in f)
def overlap(k):
    return F(sum(x*y for x,y in zip(f,f[k:])),Z)
c=overlap(2)
V=F(sum((i-m)**2*x*x for i,x in enumerate(f)),Z)
M=4096
assert sum((-1)**(i%2)*v for i,v in enumerate(f))==0
K=F(sum((i-m)**4*v*v for i,v in enumerate(f)),Z)
assert F(3,1000)*M/6< F(21,10)
z=F(21,10)
fourth=K+F(1,10**100)+6*z*z*V+z**4
second=V+z*z+F(20,M*M)*fourth
assert 1-F(10*(2048-b)**2,6*M*M)>F(9,10)
wrap=F(10,9)**4*fourth/(2048-b)**4
p=F(1,1000)
A=1-bias
N=82500
x=(bias+2*p)**2-A*A*(1-2*p)**2/N
W=(1+overlap(4))/2-c*c
y=bias**2-A*A/N+F(b-1,N)*W/(c*c)
risk=(1+second/b+1/c**2)/N+max(0,x,y)+F(1,2**32)+F(1,2**64)+5*M*wrap/b
seq=2*(144+7*66)+1+1100*(3+7*12)+1600*12
assert 50*seq<7397000
u=F(16,10**6)*8
delta=seq*u**3/6/(1-u/4)+F(1,10**6)
R=F(11,5)
assert F(2048,1100)**2+1/c**2<R**2
assert 2*wrap*M/b+bias+2*p<F(25,10000)
risk+=(R+1+M*wrap/b)**2*delta/75+2*F(25,10000)*2*R*delta+(2*R*delta)**2
print('windows',seq*5,'fourth ceiling',int(fourth)+1,'wrap trillionths',int(wrap*10**12)+1)
print('risk trillionths',int(risk*10**12)+1)
assert risk<F(1,38875)
assert F(22,7*8192)<F(7,10000)
assert 400+b+m<2048
assert F(400**2,75*b*b)>F(17,10000)
print('alternating path lower',F(400**2,75*b*b))
assert (1-F(1,2**32)-F(1,2**64))*F(16,9075)/R**2>F(36,100000)
assert risk<F(25329,10**9) and 5*(seq+500*87)==798065
