from fractions import Fraction as F
from math import comb
def H(j):
    return F(8*j*j,27*18**3)/(1-F(j*j,18**2))**2
a,d=[F(94,100)*(H(j)+F(1,10**7))+F(6,100000) for j in (1,2)]
t=F(925,1000)
success=t*F(9,10)*F(99,100)
bias=2*a/t
assert bias<F(1,3000)
assert 2*(100000*success-81400)**2>20*100000
assert 2*(1600*success-1100)**2>55*1600
assert F(8,3)**20>2**28 and F(8,3)**55>74*2**64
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
N=81400
p=F(1,1000)
A=1-bias
x=(bias+2*p)**2-A*A*(1-2*p)**2/N
W=(1+overlap(4))/2-c*c
y=bias**2-A*A/N+F(b-1,N)*W/(c*c)
base=(1+V/b+1/c**2)/N+max(0,x,y)
seq=2*(144+7*66)+1+b*(3+7*12)
n=1100000000
eta=F(99,100)
gain=F(16,10**6)
a=1+gain
v=(1-eta)/(n*eta)
z=1/(n*eta)
m2=gain**2+a*a*v
m4=gain**4+6*gain**2*a*a*v+4*gain*a**3*v*z+a**4*(3*v*v+v*z*z)
m3=F(4800,10**18)
assert m3*m3>=m2*m4
innovation=(56*a)**2*v
h=F(5,10000)
delta=innovation+seq*F(8**3,6)*m3+12*h*h+F(1,10**6)
print('block mean photons',n,'run',74*n,'drive TV trillionths',int(seq*F(8**3,6)*m3*10**12)+1)
R=F(11,5)
assert F(2048,b)**2+1/c**2<R**2
pre=base+(R+1)**2*delta/74
assert pre<F(52,10000)**2
risk=pre+4*R*delta*F(52,10000)+(2*R*delta)**2+F(1,2**28)+F(1,2**64)
print('windows',seq*5,'TV ceiling trillionths',int(delta*10**12)+1)
print('risk ceiling trillionths',int(risk*10**12)+1)
for e in [F(0),F(1,100),F(1,20)]:
    # l=.06, radius <.085
    k=F(915,1000)
    z=e/k
    lower=4/(100000*(1+4*z*(1-z))/k+20/F(6,100)**2)
    assert lower>risk
    print('budget',e,'lower trillionths',int(lower*10**12),'reduction permille',int(1000*(1-risk/lower)))
assert risk<F(26072,10**9)
for m0 in (2,7,20,125):
    v0=[comb(2*m0,j) for j in range(2*m0+1)]
    for k in (2,4):
        assert sum(a*b for a,b in zip(v0,v0[k:]))==comb(4*m0,2*m0-k)
for j in range(51):
    e=F(j,100)
    assert 1<=1+4*e*(1-e)<=2 and 4*e*(1-e)>=e
print('pointer convolution and budget checks OK')
