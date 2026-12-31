from fractions import Fraction as F
a=F(7,2)
s=a-1
q=s/a
def r(n):return 2/a**2-4*n/(s*a**2)+n*(n-1)/(s*s*a*a)
def geom(f):
    row=[f(i) for i in range(8)]
    ans=0
    for k in range(7):
        ans+=row[0]*s**k
        row=[v-u for u,v in zip(row,row[1:])]
    assert row==[0]
    return ans
b=3/(32*a**4*(1+q**4))
def C(h):
    A=h*(h-1)
    B=(h-2)*(h-3)
    return 4*F(12,37)**2*((r(h)-r(h-2))**2*A+(r(h-2)-r(h-4))**2*B+b*b*A*B*(A+B))
K=(geom(lambda n:C(n+4))+sum((1-q)*q**n*C(n+2) for n in range(2)))/3
J=geom(lambda n:r(n)**2)+(1+q**4)*b*b*geom(lambda n:(n+4)*(n+3)*(n+2)*(n+1))/3
D=F(48,37)
from math import isqrt
def lo(x):
    return F(isqrt(int(x*10**24)),10**12)
def hi(x):
    return lo(x)+F(1,10**12)
u=v=cost=0
for h in range(2,81):
    A=h*(h-1)
    B=(h-2)*(h-3)
    p=(1-q)*q**(h-2)/3
    u+=p*q*lo(A)*abs(r(h)-r(h-2))
    v+=p/q*lo(B)*abs(r(h-2)-r(h-4))
    cost+=p*b*(q*B*hi(A)+A*hi(B)/q)/2
c=F(24,37)*(min(u,v)-cost)/hi(J*D)
assert c>0
print('commutator lower ppm',int(c*10**6),'depth constant ppm',int(c*c/32*10**6))
for k in (10,100,1000,10000):
    m=20000*k
    w=F(k,2)
    size=20*k*k
    n=size*3200
    e=hi(K/(4*w*D))
    assert F(m,m+n)+w/(size*J)<F(1,k)
    assert F(m,m+n)+e*e+F(3648,m)*(1+e)**2<F(1,k)
    print('inverse loss',k,'necessary',int(c*c*k/32)+1,'sufficient',size,'total',m+n)
assert c>F(313,1000)
assert K/(2*D)<F(2,5) and J>F(1,20)
size=410
w=F(13,2)
e=hi(K/(4*w*D))
lam=F(3,4)
for loss in [w/(size*J),(1-lam+lam*e)**2+lam**2*F(3648,18000)*(1+e)**2]:
    print('100000 retention ppm',int(F(82,100)*(1-loss)*10**6))
