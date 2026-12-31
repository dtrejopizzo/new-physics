from math import gcd
def norm(s):
 a,b=min(x for x,y in s),min(y for x,y in s)
 t=tuple(sorted((x-a,y-b) for x,y in s))
 return min(t,tuple(sorted((t[-1][0]-x,y) for x,y in t)))
def grow(s):return {(x+i,y+j) for x,y in s for i,j in E}
dirs=[(i,j) for i in range(0,5) for j in range(-5,6) if gcd(i,j)==1]
def cut(s):
 u=grow(s)
 best=(999,)
 g={x:grow([x]) for x in u}
 for i,j in dirs:
  v=sorted(u,key=lambda t:(i*t[0]+j*t[1],t))
  for k in range(max(1,len(u)//2-2),min(len(u),(len(u)+1)//2+3)):
   a,b=(len(set().union(*(g[x] for x in z))) for z in (v[:k],v[k:]))
   cost=max(a,b),a+b,max(k,len(u)-k)
   if cost<best:best,pair=cost,(v[:k],v[k:])
 return tuple(map(norm,pair))
for p,q in [(3,4)]:
 E=((0,0),(1,p),(-1,p),(0,q))
 seen={((0,0),)}
 todo=seen.copy()
 while todo and len(seen)<4000:
  todo={t for s in todo for t in cut(s)}-seen
  seen.update(todo)
 assert not todo and max(map(len,seen))<=16
 print("closed",len(seen),"private states",max(map(len,seen)))
from fractions import Fraction as F
N=100000
a,b=F(152,1000),F(157,1000)
c,d=F(97,100)*F(67,840)*(F(1,3)-F(48,5000))*7/44,F(67,840)*50/(3*314)
lo,hi=F(689976,10**6),F(698212,10**6)
D=2*(F(9,100)+F(32,100)*(a+c)-F(64,100)*b*d)
H=(1+8*(b+d)+64*b*d)/100
L=(81-72*(b+d)+64*a*c)/100
V=D*L*lo**2+L*(1+8*(a+c)+64*a*c)/100
bias=max(abs(1-q*lo/p),abs(1-q*hi/p))
loss=F(4,N)+(1-F(4,N))*bias**2*H*(1-H)/V
print("upper ppm slope intercept",40,1+int(loss*10**6))
print("retained ppm",int((1-loss)*10**6))
print("terminal trace floor ppm",10**6//N)
