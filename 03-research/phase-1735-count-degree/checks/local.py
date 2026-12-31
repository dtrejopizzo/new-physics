from itertools import combinations,product
from fractions import Fraction as F
def det(A):
    if not A:return 1
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in A[1:]]) for i,x in enumerate(A[0]) if x)
def word(g,R):
    def row(a,r,b):
        return [(-1)**(r*(j//2))*(int(b[j]==a) if a<2 else (-1)**((a-2)*b[j]+j%2)) for j in range(2*g)]
    v={b:det([row(a,r,b) for a,r in R]) for b in product(range(2),repeat=2*g)}
    p=sum(x*x for x in v.values())
    dx=sum(x*x*(2*g-2*sum(b)) for b,x in v.items())
    dy=sum(x*v[b[:j]+(1-b[j],)+b[j+1:]] for b,x in v.items() for j in range(2*g))
    c=tuple(sum(a==i for a,r in R) for i in range(4))
    return p,dx,dy,c,(4*g)**(2*g)*2**sum(c[2:])
g=2
a,t=F(1,20),F(4,5)
v=t*t*F(3,4)+a*(1-a)+(a+t)*(1-a-t)
mu=a+t/2
M=[F(0)]*256
D=M.copy()
u=M.copy()
for J in combinations(range(8),4):
    p,x,y,c,d=word(g,[(j//2,j%2) for j in J])
    if p:
        i=sum(1<<j for j in J)
        M[i],D[i]=F(p,d),F(x,d)
for j in range(8):
    b=1<<j
    for f in (M,D):
        for i in range(256):
            if i&b:continue
            l,h=f[i],f[i+b]
            f[i]=(1-a)*l+(1-a-t)*h
            f[i+b]=a*l+(a+t)*h
assert sum(M)==1 and sum(D)==0 and min(M)>0
for i in range(256):
    u[i]=sum(((i>>j)&1)*(1 if j<2 else -1) for j in range(4))
R=[d-t/v*z*p for p,d,z in zip(M,D,u)]
energy=sum(x*x/p for x,p in zip(R,M))
assert sum(x*x/p for x,p in zip(D,M))==energy+g*t*t/v
def moments(f):
    f=f.copy()
    for j in range(8):
        b=1<<j
        for i in range(256):
            if i&b:continue
            l,h=f[i],f[i+b]
            f[i],f[i+b]=l+h,h-mu*(l+h)
    return f
m,r=moments(M),moments(R)
assert m[0]==1 and r[0]==0
for i in range(1,256):
    j=(i-1)&i
    while j:
        r[i]-=r[j]*m[i^j]
        j=(j-1)&i
assert all(r[1<<j]==0 for j in range(8))
noise=min(a*(1-a),(t+a)*(1-a-t))
bound=sum(x*x/noise**bin(i).count('1') for i,x in enumerate(r))
assert 0<energy<=bound
print('x linear energy',g*t*t/v,'residual millionths down',int(energy*10**6))
print('nonzero quotient coefficients by degree',[sum(bool(x) and bin(i).count('1')==k for i,x in enumerate(r)) for k in range(9)])
