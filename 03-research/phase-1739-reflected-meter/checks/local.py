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
assert V==F(m*m,4*m-1)
d=F(7,10000)
p=F(1,1000)
D=1600*d*d
W=(1+overlap(4))/2-c*c+4*D*((1-overlap(4))/2+4*D)
A=1-bias
B=A*(1-2*D)
N=82500
x=(bias+2*p)**2-A*A*(1-2*p)**2/N
y=(bias+2*D)**2-B*B/N+F(b-1,N)*W/(c*c)
assert 2*(1600*F(83595,100000)-b)**2>60*1600
assert F(8,3)**23>2**32 and F(8,3)**60>75*2**64
risk=(1+V/b+1/c**2)/N+max(0,x,y)+F(1,2**32)+F(1,2**64)
print('scaled corrections',int(x*10**12),int(y*10**12))
print('risk',risk,1+int(risk*10**12))
assert risk<F(1,38875)
assert (2*d*1600)**2<6
upper=1-d*d*(b-1)*(2*b-1)/6
assert upper**2+1/(75*c*c)<F(9,10)**2
print('unprotected mean upper',upper,'projected risk > 1/100')
