from fractions import Fraction as F
m,n=20000,79996
A,B=F(65,66),F(67,840)
al,au=F(152,1000),F(157,1000)
bl,bu=B*(F(1,3)-F(48,5000))*7/44,B*50/(3*314)
c2=A*B*(1-F(64,1000)*3/5)**2/(3*F(22,7))**2
v=F(11*89,10000)/m
g=F(78,100)
risk=(2*F(11*89,10000)+F(82,100)**2*F(11,10)*(au+bu))/(4*n*g*g*c2)+4*F(4,10)**2*v/g**2
print('slope MSE upper millionths',1+int(risk*10**6))
def grid(l,h):
 for i in range(16):yield l+(h-l)*i/16,l+(h-l)*(i+1)/16
def bounds(S,T):
 H=F(1,100)+F(8,100)*S+F(64,100)*T
 M=F(2,10)+F(8,10)*S
 Y=3*M-2*H
 ht=F(16,100)*S+F(256,100)*T
 he=F(2,10)+F(6,10)*S-F(32,10)*T
 yt=F(48,10)*S-2*ht
 ye=6-6*S-2*he
 return H,M,Y,ht,he,yt,ye
from itertools import product
loss=[]
tuned=[]
flat=[]
for a in grid(al,au):
 for b in grid(bl,bu):
  z=[bounds(s,t) for s,t in product((a[0]+b[0],a[1]+b[1]),(a[0]*b[0],a[1]*b[1]))]
  H,M,Y,ht,he,yt,ye=[(min(x),max(x)) for x in zip(*z)]
  assert min(ht+he+yt+ye)>0
  r=F(n,m)*F(9,100)
  w=tuple(9*M[i]-2*H[1-i]-Y[1-i]**2+r*ye[i]**2 for i in range(2))
  u=tuple(H[i]*(4-Y[1-i])+r*ye[i]*he[i] for i in range(2))
  v=H[0]*(1-H[1])+r*he[0]**2
  det=w[0]*v-u[1]**2
  assert det>0 and min(w+u)>0
  err=max(abs(ht[i]*w[i]-yt[1-i]*u[1-i]) for i in range(2))
  loss.append(1-F(n,80000)/(1+err**2/(yt[0]**2*det)))
  for coeff,record in [(7,tuned),(4,flat)]:
   # Contrast Y-coeff H. Its sensitivity is yt-coeff ht.
   deriv=yt[0]-coeff*ht[1]
   assert deriv>0
   delta=max(abs(ht[i]*w[i]-yt[1-i]*u[1-i]+coeff*(yt[i]*(v if i==0 else H[1]*(1-H[0])+r*he[1]**2)-ht[1-i]*u[1-i])) for i in range(2))
   record.append(1-F(n,80000)/(1+delta**2/(deriv**2*det)))
print('tuned and flat loss ppm',*[1+int(max(x)*10**6) for x in (tuned,flat)])
print('original loss upper ppm',1+int(max(loss)*10**6))
print('slope loss ppm',50)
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
for p,q in [(1,-1)]:
 E=((0,0),(1,p),(-1,p),(0,q))
 seen={((0,0),)}
 todo=seen.copy()
 while todo and len(seen)<4000:
  todo={t for s in todo for t in cut(s)}-seen
  seen.update(todo)
 print(p,q,len(todo),len(seen),max(map(len,seen)))
A={s for s in seen if len(s)<=16 and len(grow(s))<=32}
print(len(A))
def good(s):
 u=grow(s)
 for i,j in dirs:
  v=sorted(u,key=lambda t:(i*t[0]+j*t[1],t))
  for k in range(max(1,len(v)-16),min(len(v),17)):
   if norm(v[:k]) in A and norm(v[k:]) in A:return True
 return False
while A:
 B={s for s in A if good(s)}
 print(len(B))
 if A==B:break
 A=B
print(max(x for s in A for x,y in s),max(y for s in A for x,y in s))
assert A
print('root present',((0,0),) in A)
