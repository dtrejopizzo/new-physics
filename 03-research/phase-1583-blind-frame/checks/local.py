from fractions import Fraction as Q
from itertools import combinations,product
pairs=list(combinations(range(6),2))
def coords(a,b):
 return [a[i]*b[i]-a[5]*b[5] for i in range(5)]+[a[i]*b[j]+a[j]*b[i] for i,j in pairs]
def add(a,b,s=1):
 return [x+s*y for x,y in zip(a,b)]
def vec(i,j,s):
 return [int(k==i)+s*int(k==j) for k in range(6)]
frames=[]
for a,b in combinations(pairs,2):
 if set(a)&set(b):continue
 for s,t,h in product((-1,1),repeat=3):
    u,v=vec(*a,s),vec(*b,t)
    U,V=coords(u,u),coords(v,v)
    frames.append((add(U,V),add(U,V,-1),[2*h*x for x in coords(u,v)]))
assert len(frames)==360
for i,j in product(range(20),repeat=2):
 g=1+(i==j) if max(i,j)<5 else 2*int(i==j)
 assert sum(p[i]*p[j] for p,d,f in frames)==96*g
 assert sum(d[i]*d[j]+f[i]*f[j] for p,d,f in frames)==288*g
 assert sum(d[i]*f[j]-f[i]*d[j] for p,d,f in frames)==0
assert all(sum(p[i] for p,d,f in frames)==0 for i in range(20))
n=360*3*92
assert n<=100000
r=Q(1155,1000)
assert r*r>Q(4,3)
a,b=Q(62,1000),Q(36,1000)
assert a*a>=Q(3840,10**6) and b*b>=Q(1280,10**6)
k=Q(82,75)
bias=Q(6,25)+r*(a+b)+a*b
v=(960*(r+b)**2+320*(r+a)**2)/n+2*20*1920*320/Q(n*n)
risk=(bias*bias+v)/(k*k)
print('frames',len(frames),'Gram entries',3*400,'trials',n)
print('risk',risk,'upper thousandths',1+int(1000*risk))
