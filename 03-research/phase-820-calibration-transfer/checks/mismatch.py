from fractions import Fraction as F
from math import factorial
def upper(x):
    assert abs(x)<=1
    return sum(x**i/F(factorial(i)) for i in range(13))+3*abs(x)**13/factorial(13)
def lower(x):
    assert x>=0
    return sum(x**i/F(factorial(i)) for i in range(22))
N=6250
xi=F(1,5000)
D=F(1,50)
delta=F(1,50)
lam=F(2,25)
beta=F(3,20)
gain=F(21,5)
lo=2*gain*(F(7,100)-D/4-delta/8-4*xi-lam**2/16)
hi=2*gain*(F(1,8)+2*xi)
vmax=F(33,100)+D+(beta+lam)/16+2*xi
assert lo>0
factor=max([F(1,2)]+[max(abs(1-r),F(1,3))+r/24 for r in (lo,hi)])
bias=factor*F(5,31)+hi*9/(8*4096)
risk=bias*bias+2*gain**2*vmax/4000
assert risk<F(1,100)
print('gain interval',lo,hi,'second moment cap',vmax,'risk',risk)
x,y,z=F(929,10000),-F(1083,10000),-F(1084,10000)
a=F(1,20)
assert upper(x)<=1+2*a-F(255,100000)
assert upper(y)<=1-2*a-F(255,100000)
assert 2*(upper(a)-1-a)<=F(255,100000)
assert upper(z)+2*(upper(a)-1)<=1
assert 2/lower(F(4))<F(37,1000)
for mu in [F(49,400),F(1,8)]:
    v=F(1,4)
    fail=1/lower(2*(F(2*N,3)-4000)**2/N)
    for i,j,k,t in [(x,y,-a*F(7,100),F(7,10)),(z,z,a*F(33,100),F(4,5))]:
        mgf=((v+mu)*upper(-t*i)/2+(v-mu)*upper(-t*j)/2+1-v+2*upper(-t*k))/3
        fail+=1/lower(-4*t-N*(mgf-1))
    print('standard',mu,'acceptance floor per thousand',int((1-fail)*1000))
    assert fail<F(41,100)
