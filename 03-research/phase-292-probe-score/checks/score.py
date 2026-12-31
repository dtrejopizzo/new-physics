from math import sqrt,atan2,cos,sin
def eig(a):
 n=len(a)
 v=[[float(i==j) for j in range(n)] for i in range(n)]
 for _ in range(8):
  for i in range(n):
   for j in range(i):
    if abs(a[i][j])<1e-12:continue
    t=atan2(2*a[i][j],a[i][i]-a[j][j])/2
    c,s=cos(t),sin(t)
    for b in (v,a):
     b[i],b[j]=[c*x+s*y for x,y in zip(b[i],b[j])],[c*y-s*x for x,y in zip(b[i],b[j])]
    for row in a:row[i],row[j]=c*row[i]+s*row[j],c*row[j]-s*row[i]
 return sorted([(a[i][i],v[i]) for i in range(n)],reverse=True)
def blocks(d,r):
 s=r*r
 q=1-d
 for group in [[3,6,12,9],[5,10],[0,15],[1,4],[2,8],[7,13],[11,14]]:
  n=len(group)
  b=[[[0]*n for _ in group] for _ in range(13)]
  for i,x in enumerate(group):
   h=x%2;m=bin(x).count("1")-h
   for p in range(2):
    z=[h*s,1-s+s*h][p]
    k=6*p
    b[k][i][i]=z*d*q**m
    for j in range(1,4):
     if x>>j&1:b[k+j][i][i]=d*q**(m-1)*(1-d*z)
    for j in range(i):
     y=group[j]
     if x^y==5:b[k+4][i][j]=b[k+4][j][i]=d*r*q**(m-1+h)*(-1 if x&2 else 1)
     if x^y==10:b[k+5][i][j]=b[k+5][j][i]=d*q**(m-1)*(1-d*z)*(-1 if x&4 else 1)
     if x^y==15:b[12][i][j]=b[12][j][i]=(-1 if x in (5,10,0,15) else 1)
  yield b
def solve(d,r,N):
 bs=list(blocks(d,r))
 w=[0,0,0,0,-.7,-.7,0,0,0,0,-.7,.7,.04]
 best=-10
 for l in range(N):
  null=[]
  for g,b in enumerate(bs):
   a=[[sum(t*y for t,y in zip(w[:-1],u)) for u in zip(*row)] for row in zip(*b[:-1])]
   def item(e,k):
    val,v=e
    return val,[sum(x*y*z for x,row in zip(v,M) for y,z in zip(v,row)) for M in b[:12]]+[k*sum(x*y*z for x,row in zip(v,b[12]) for y,z in zip(v,row))],v
   if not g:
    V=[.6,.5,.6,0]
    V=[x/sqrt(sum(y*y for y in V)) for x in V]
    target=item((sum(x*y*z for x,row in zip(V,a) for y,z in zip(V,row)),V),0)
   for k in ([-1,1] if g<3 else [0]):
    E=eig([[x+k*w[-1]*y for x,y in zip(row,R)] for row,R in zip(a,b[12])])
    null.append(item(E[int(k==1 and g==0)],k))
  top=max(null)
  gap=target[0]-top[0]
  if gap>best:best=gap;res=(gap,target[0],top[0],w[:],target[2])
  w=[x+.35/(1+l/80)**.8*(y-z) for x,y,z in zip(w,target[1],top[1])]
  for i in (0,1,6,7):
   j=i+2;k=i+4
   E=eig([[w[i],w[k]],[w[k],w[j]]])
   w[i],w[j],w[k]=[sum(min(1,max(-1,x))*v[a]*v[b] for x,v in E) for a,b in [(0,0),(1,1),(0,1)]]
 return res
def explore():
 for d in (.8,.9,.7):print(d,solve(d,.7,1800))

from fractions import Fraction as F
w=[F(x,100000) for x in [1387,28778,-3771,-24365,-8960,14976,-30290,-68021,-36,28020,-8960,-46209,1745]]
def inertia(a):
 n=0
 while a:
  t=a[0][0]
  assert t
  n+=int(t<0)
  a=[[x-y*row[0]/t for x,y in zip(row[1:],a[0][1:])] for row in a[1:]]
 return n
def square(w):
 z=w[:]
 for i in (0,1,6,7):
  j=i+2;k=i+4
  a,b,c=w[i],w[j],w[k]
  z[i],z[j],z[k]=a*a+c*c,b*b+c*c,c*(a+b)
  assert abs(a)+abs(c)<1 and abs(b)+abs(c)<1 or (max(abs(a),abs(b))<1 and (1-a)*(1-b)>c*c and (1+a)*(1+b)>c*c)
 return z
for g,b in enumerate(blocks(F(4,5),F(7,10))):
 def mat(w,k=0):
  return [[sum(x*y for x,y in zip(w[:12]+[w[12]*k],u)) for u in zip(*row)] for row in zip(*b)]
 for k in ([-1,1] if g<3 else [0]):
  a=mat(w,k)
  assert inertia([[(-F(4,10000) if i==j else 0)-x for j,x in enumerate(row)] for i,row in enumerate(a)])==int(g==0 and k==1)
 if not g:
  v=[6,5,6,0]
  def avg(w):return sum(x*y*z for x,row in zip(v,mat(w)) for y,z in zip(v,row))/194
  print(avg(w),avg(square(w)))
  assert avg(w)>F(118,100000) and avg(square(w))<F(452,10000)
u=F(3,200)
gain=u*(F(118,100000)+F(2,10000))-u*u*F(452,10000)/(1-u)
assert gain>F(1,100000)
assert (1-u*F(2,10000))*(1-u*F(118,100000)+u*u*F(452,10000)/(1-u))<1-F(1,100000)
print('Exact Gaussian inertia, target moments and reciprocal test OK')
