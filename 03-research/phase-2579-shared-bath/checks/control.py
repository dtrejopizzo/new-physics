from fractions import Fraction as F
from math import factorial
def mul(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def adj(a):
    return tuple(a[i].conjugate() for i in (0,2,1,3))
I=(1,0,0,1)
u=(4,1j,1j,4)
v=(4+1j,0,0,4-1j)
assert mul(u,v)!=mul(v,u)
for a0 in (u,v):
    assert mul(adj(a0),a0)==tuple(17*t for t in I)
for m in (v,adj(v)):
    z=mul(m,u)
    assert tuple(x+y for x,y in zip(z,adj(z)))==tuple(32*t for t in I)
for h in range(4):
    for k in range(4):
        assert sum((-1)**bin((h^k)&j).count('1') for j in range(4))==4*(h==k)
n,T,d=25000,50000,128
a,c,s=F(4,5),F(16,17),F(98,100)**2
w=F(3,1000)
r=s*a*c*(1-(d*w)**2/2)/2
z=n*r*r/200
upper=4*s/(n*F(4,5)**2*r*r)+8/sum(z**i/factorial(i) for i in range(50))
upper+=8*T*(F(22,7)/(200000-w))**2
f=1-F(99,100)**2
C=(1-f)*a*a/(d*(1-a*a))+f*a*a/2
lower=1/(1+T*C/4)
print('upper ppm',int(upper*10**6)+1,'local lower ppm',int(lower*10**6),'ratio upper ppm',int(upper/lower*10**6)+1)
assert upper<F(227,100000) and lower>F(398,100000)
