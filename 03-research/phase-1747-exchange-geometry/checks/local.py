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
for k in range(4096):
    assert sum((1<<j)*(((k>>j)&1)+(((4095-k)>>j)&1)) for j in range(12))==4095
signs=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
assert all(sum(column)==0 for column in zip(*signs))
N=82500
p=F(1,1000)
A=1-bias
x=(bias+2*p)**2-A*A*(1-2*p)**2/N
W=(1+overlap(4))/2-c*c
y=bias**2-A*A/N+F(b-1,N)*W/(c*c)
base=(1+V/b+1/c**2)/N+max(0,x,y)
seq=2*(144+7*66)+1+b*(3+7*12)
u=8*F(16,10**6)
h=F(5,10000)
M=2*10**17
g=F(16,10**6)
var=F(100,99)*(1+F(1,100**2))-1
extra=(8*seq*(1+g))**2*var/M
delta=seq*u**3/6/(1-u/4)+12*h*h+F(1,10**6)+extra
print('total quanta',M*75,'extra TV trillionths',int(extra*10**12)+1)
R=F(11,5)
assert F(2048,b)**2+1/c**2<R**2
pre=base+(R+1)**2*delta/75
assert pre<F(51,10000)**2
risk=pre+4*R*delta*F(51,10000)+(2*R*delta)**2+F(1,2**32)+F(1,2**64)
print('windows',seq*5,'TV ceiling trillionths',int(delta*10**12)+1)
print('risk ceiling trillionths',int(risk*10**12)+1)
assert risk<F(1,38875)
assert risk<F(25722,10**9)
# Ordered pulse witness
imag=(F(5,4)-1)*F(1,2)/2
assert imag==F(1,16)
r=F(1,10000)
# bound all higher density orders by a geometric majorant
tail=F(9,16)*(8*r)**3/(1-8*r)
assert 4*imag*r*r-tail>F(2,10**9)
print('coefficient',4*imag,'scaled remainder',tail)
# Real kernel vs suffix decomposition
w=[1,-2,3,-1]
u=[F(1,3),F(-1,5),0,F(1,2)]
H=[F(1),F(11,10),F(11,10),F(5,4)]
direct=sum(w[i]*w[j]*(H[min(i,j)]*(1+u[i]*u[j])-1) for i in range(4) for j in range(4))
a=[x*y for x,y in zip(w,u)]
assert direct==sum(a)**2+sum((H[i]-H[i-1])*(sum(w[i:])**2+sum(a[i:])**2) for i in range(1,4))
print('suffix identity',direct)
