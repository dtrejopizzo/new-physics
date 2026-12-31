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
assert F(15,10**6)<F(39,10000)**2
assert 100000*F(14,1000)**2>19
assert F(39,10000)/F(1,20)+F(2,2**19)<F(79,1000)
tv2=F(1625,4715172)*F(23,10)**9
assert tv2<F(4,5)**2
print("duration 23/10 TV squared upper",tv2)
print("duration 12 slope > 64/1000, risk < 79/1000")
