from fractions import Fraction as F
from math import comb
def power(n):
    return [(-1)**(j//2)*comb(n,j//2) if j%2==0 else 0 for j in range(2*n+1)]
def diff(a):
    return [j*a[j] for j in range(1,len(a))]
def inner(a,b):
    return sum(F(2*x*y,i+j+1) for i,x in enumerate(a)
               for j,y in enumerate(b) if (i+j)%2==0)
u=power(1)
g=power(5)
v=g
for _ in range(4):
    v=diff(v)
from math import factorial
a=power(3)
b=[0,0]+[12*x for x in a]
def moment(f,j):
    return inner(f,[0]*j+[1])
def overlap(f,h,R):
    return sum(F((-1)**j*R**(2*j),factorial(2*j))*moment(f,2*j)*moment(h,2*j) for j in range(32))
R=6
def norm(f):
    return inner(f,f)
def cap(f,h):
    return (norm(f)+1)*(norm(h)+1)
def err(f,h):
    return cap(f,h)*F(R**64,factorial(64))
def lower(f,h,k,l):
    return overlap(f,h,R)*overlap(k,l,R)-err(f,h)*cap(k,l)-err(k,l)*(cap(f,h)+err(f,h))
d=lower(u,a,v,b)+lower([-z for z in u],b,v,a)
S=norm(a)+norm(b)
assert d>0 and S>1
s2=(F(3,5)*R*d/(2*F(22,7)*S))**2/(norm(u)*norm(v))
assert s2>F(64,1000)**2
def square_bounds(f,h):
    t=abs(overlap(f,h,R))
    e=err(f,h)
    return max(0,t-e)**2,(t+e)**2
L,H=[sum(square_bounds(f,h)[i]/norm(f) for f in (u,v) for h in (a,b)) for i in (0,1)]
du=-lower([-z for z in u],a,v,b)-lower(u,b,v,a)
kl=4*d*d/(norm(u)*norm(v)*H**2)
kh=4*du*du/(norm(u)*norm(v)*L**2)
assert F(1276,10000)<kl<=kh<F(1277,10000)
assert kh<F(36,100)**2
N=100000
eps=F(3,10000)
tau=F(57,1000)
k=F(36,100)
gap=F(64,1000)-tau-2*k*eps
assert N*gap**2/(2*k*k)>17
assert (1+k*k)/N<F(337,100000)**2
risk=(F(337,100000)+2*eps)/tau+F(1,2**17)
assert risk<F(7,100)
print("1276/10000 < squared contrast ratio < 1277/10000")
print("risk upper with cell error 3/10000",risk)
print("rejection probability < 1/131072")
