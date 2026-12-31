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
n=26000000
eta=F(99,100)
noise=(1-eta)/eta
E=2*n+1
momentum=50000
q2=E-momentum-F(1,4*momentum)
relative=(F(1,4*momentum)+noise/2)/q2
assert relative<F(1,10**10)
assert eta*q2>7100**2
assert eta*momentum+(1-eta)/2<224**2
print('relative variance',relative)
gain=F(16,10**6)
v=(1+gain)**2*relative
m2=gain**2+v
m4=gain**4+6*gain**2*v+3*v*v
m3=F(9450,10**18)
assert m3*m3>=m2*m4
h=F(5,10000)
delta=seq*F(8**3,6)*m3+12*h*h+F(1,10**6)
print('block mean photons',n,'run',75*n,'drive TV trillionths',int(seq*F(8**3,6)*m3*10**12)+1)
R=F(11,5)
assert F(2048,b)**2+1/c**2<R**2
pre=base+(R+1)**2*delta/75
assert pre<F(51,10000)**2
risk=pre+4*R*delta*F(51,10000)+(2*R*delta)**2+F(1,2**32)+F(1,2**64)
print('windows',seq*5,'TV ceiling trillionths',int(delta*10**12)+1)
print('risk ceiling trillionths',int(risk*10**12)+1)
assert risk<F(1,38875)
assert risk<F(25722,10**9)
assert m4<F(1,2*10**9)**2
zz=132+12*b
single=seq-7*zz
slope=(1+gain)*(56+2*56*(12*h+F(1,10**6))+(zz*56**3+single*8**3)*F(1,4*10**9))/7100
assert 224*slope+slope*slope/2<2
# One-radian fresh gate, n=50000, eta=.99
lo=F(5,10**8)
assert noise/2*(1-F(2,4000))**2*(1-2*lo)**2>100001*lo
assert F(1,4000)**2>lo
for s in [F(1,2),F(3),F(50000)]:
    energy=2*s+2*noise*s*s
    assert (F(1,4)/s+noise/2)/(energy-s)==F(1,4)/s**2
print('fresh one-radian loss above',lo,'at 50000')
