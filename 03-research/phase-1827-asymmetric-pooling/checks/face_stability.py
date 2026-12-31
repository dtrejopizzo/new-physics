from fractions import Fraction as F
from math import comb
from itertools import product
class P(dict):
 def __add__(s,t):
    r=P(s)
    for k,v in poly(t).items():r[k]=r.get(k,0)+v
    return r
 __radd__=__add__
 def __mul__(s,t):
    r=P()
    for a,b in product(s,poly(t)):
        k=tuple(i+j for i,j in zip(a,b))
        r[k]=r.get(k,0)+s[a]*poly(t)[b]
    return r
 __rmul__=__mul__
 def __neg__(s):return s*(-1)
 def __sub__(s,t):return s+(-t)
 def __rsub__(s,t):return -s+t
 def __pow__(s,n):return s*(s**(n-1)) if n else poly(1)
def poly(t):return t if isinstance(t,P) else P({(0,0,0,0):F(t)})
d,a,b,c=[P({tuple(int(i==j) for j in range(4)):F(1)}) for i in range(4)]
w=c*F(1,3);z=w+b*F(1,2);y=z+a;u=d;x=1-u
def pair(a,b):
    A=43+82*a
    B=43+82*b
    n=25*(a*B+b*A)
    return n,A*B-F(5,2)*n
i,j=pair(x,w);k,l=pair(y,z)
num=2*j*l
den=num+i*l+j*k
B=F(29,10)*y+F(2,5)*z;H=F(23,10)*z;G=F(2,3)*y
Z=F(43,50)*(u*(2-B-H)**2+x*((F(29,10)**2*y+F(62,25)*z)*(1-y)+F(23,10)**2*z*(1-z)))+F(268,75)*(u*G**2+x*F(4,9)*y*(1-y))+F(5,2)*x*((1-H-G)**2+(1-B)**2)
goal=F(5,6)+u*F(1,6)-F(5,18)*(y+z+w)+F(68,1000)*(y+z+w-u)-F(1,2000)*(u+y+z+w)
R=(2*goal*den-num)*(x+Z)-Z*den
n=max(map(sum,R))
def subindices(m):
 return product(*(range(i+1) for i in m))
def cert(cap):
 vals=[]
 for m in product(range(n+1),repeat=4):
    if sum(m[1:])>n or m[0]>n:continue
    t=F(0)
    for h in subindices(m):
        if h not in R:continue
        v=R[h]*cap**sum(h)
        left=n
        v*=F(comb(m[0],h[0]),comb(n,h[0]))
        for i,j in zip(m[1:],h[1:]):
            v*=F(comb(i,j),comb(left,j))
            left-=j
        t+=v
    if sum(m):vals.append((t,m))
    else:assert t==0
 print(n,len(vals),min(vals))
 assert n==8 and len(vals)==1484 and min(vals)[0]>0
cert(F(1,20))
# The 1/10 cube has a true obstruction for the charged local comparison
# of this particular dual trial at the pure leading deficit vertex.
assert sum(v*F(1,10)**m[0] for m,v in R.items() if sum(m[1:])==0)<0
assert F(33,10)**2-F(29,10)**2==F(62,25)
assert F(29,10)+F(2,5)-F(23,10)==1
assert F(43,25)/8/F(24,25)<F(1,4)-F(1,40)
assert 1/(2*F(43,25)+F(164,25*64))>F(1,4)+F(1,40)
# Alternating leakage around a cycle, padded by complete omissions
for n0 in (4,8,100):
    tails=[F(1,20) if j%2 else F(1,40) for j in range(n0)]
    assert sum(tails)==sum(tails[j-1] for j in range(n0))
    assert sum(2*z0*(1-z0) for z0 in tails)/F(3*n0,2)==F(23,480)
print('charged obstruction at 1/10 and positive mixing controls OK')

# Independent simplex domain with pointwise trace cap
w=c*F(1,3);z=w+b*F(1,2);y=z+a;u=d+y+z+w;x=1-u
def pair(a,b):
    A=43+82*a
    B=43+82*b
    n=25*(a*B+b*A)
    return n,A*B-F(5,2)*n
i,j=pair(x,w);k,l=pair(y,z)
num=2*j*l
den=num+i*l+j*k
B=F(29,10)*y+F(2,5)*z;H=F(23,10)*z;G=F(2,3)*y
Z=F(43,50)*(u*(2-B-H)**2+x*((F(29,10)**2*y+F(62,25)*z)*(1-y)+F(23,10)**2*z*(1-z)))+F(268,75)*(u*G**2+x*F(4,9)*y*(1-y))+F(5,2)*x*((1-H-G)**2+(1-B)**2)
goal=F(5,6)+u*F(1,6)-F(5,18)*(y+z+w)-F(1,500)*u
R=(2*goal*den-num)*(x+Z)-Z*den
n=max(map(sum,R))
def subindices(m):
 return product(*(range(i+1) for i in m))
def cert(cap):
 vals=[]
 for m in product(range(n+1),repeat=4):
    if sum(m)>n:continue
    t=F(0)
    for h in subindices(m):
        if h not in R:continue
        v=R[h]*cap**sum(h)
        left=n
        for i,j in zip(m,h):
            v*=F(comb(i,j),comb(left,j))
            left-=j
        t+=v
    if sum(m):vals.append((t,m))
    else:assert t==0
 print(n,len(vals),min(vals))
 assert n==8 and len(vals)==494 and min(vals)[0]>0
cert(F(1,10))
