from fractions import Fraction as F
from math import factorial
L=6
g=F(9,50)
ell=F(1,5000)
e=F(1,20)
area=3*F(22,7)/4+e
alpha=area/(2*g)
assert alpha<7
rho=F(1,4)
assert (rho-e)**2>=4*ell*alpha**2*(1+4*ell*g*g)
xi=F(3,2)*rho**L
assert 4*xi<=F(1,500)
assert 2*g*L<=F(11,5) and 4*g*L**2<=26
d=L*g*g/2
low=sum((-d)**i/F(factorial(i)) for i in range(6))
assert low/8>F(113,1000)
print('local displacement below 7, photons below',L*49)
print('trace distance cap',xi,'aggregate error',4*xi)
print('dimensionless peak and slew',2*g*L,4*g*L**2)
print('visibility floor',low)
# Exact convolution identity for a complex matrix surrogate using Gaussian integers
def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c
def add(xs):
    xs=list(xs)
    return tuple(sum(v) for v in zip(*xs))
roots=[(1,0),(0,1),(-1,0),(0,-1)]
def ft(f,r):
    return add(mul(f[j],roots[-j*r%4]) for j in range(4))
f=[(1,0)]+[(0,0)]*3
for k in range(L):
    a=[(j+k,1-k*j) for j in range(4)]
    new=[add(mul(f[j],a[(h-j)%4]) for j in range(4)) for h in range(4)]
    for r in range(4):
        assert ft(new,r)==mul(ft(f,r),ft(a,r))
    f=new
print('convolution identities',4*L)
