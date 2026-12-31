from math import prod
def blocks(d,r,ds=None,ss=None):
 s=r*r if ss is None else ss
 A=d
 D=[u*u for u in A] if ds is None else ds
 d=D[0]
 q=[1-u for u in D]
 for group in [[3,6,12,9],[5,10],[0,15],[1,4],[2,8],[7,13],[11,14]]:
  n=len(group)
  b=[[[0]*n for _ in group] for _ in range(13)]
  for i,x in enumerate(group):
   h=x%2;m=bin(x).count("1")-h
   for p in range(2):
    z=[h*s,1-s+s*h][p]
    k=6*p
    b[k][i][i]=z*d*prod(q[l] for l in range(1,4) if x>>l&1)
    for j in range(1,4):
     if x>>j&1:b[k+j][i][i]=D[j]*prod(q[l] for l in range(1,4) if l!=j and x>>l&1)*(1-d*z)
    for j in range(i):
     y=group[j]
     if x^y==5:b[k+4][i][j]=b[k+4][j][i]=A[0]*A[2]*r*prod(q[l] for l in (1,3) if x>>l&1)*(-1 if x&2 else 1)
     if x^y==10:b[k+5][i][j]=b[k+5][j][i]=A[1]*A[3]*(q[2] if x&4 else 1)*(1-d*z)*(-1 if x&4 else 1)
     if x^y==15:b[12][i][j]=b[12][j][i]=(-1 if x in (5,10,0,15) else 1)
  yield b
from math import log
def inverse(a):
 n=len(a)
 b=[r+[float(i==j) for j in range(n)] for i,r in enumerate(a)]
 det=1
 for i in range(n):
  k=max(range(i,n),key=lambda j:abs(b[j][i]))
  b[k],b[i]=b[i],b[k]
  t=b[i][i]
  det*=t if k==i else -t
  b[i]=[x/t for x in b[i]]
  for j in range(n):
   if j!=i:
    u=b[j][i]
    b[j]=[x-u*y for x,y in zip(b[j],b[i])]
 return det,[r[n:] for r in b]
def mul(a,b):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def tr(a,b):return sum(x*y for r,c in zip(a,zip(*b)) for x,y in zip(r,c))
def design(d,r=.7,V=(6,5,6,0)):
 bs=list(blocks(d,r))
 terms=[]
 for g,b in enumerate(bs):
  n=len(b[0])
  for k in ([-1,1] if g<3 else [0]):
   terms.append((b[:12]+[[[k*x for x in row] for row in b[12]]]+[[[-float(i==j) for i in range(n)] for j in range(n)]],-1 if k==1 and not g else 1))
 p=[sum(x*y*z for x,row in zip(V,M) for y,z in zip(V,row))/sum(x*x for x in V) for M in bs[0]]
 def cost(w,mu,full=True):
  f=w[-1];G=[0.]*13+[1.];H=[[0.]*14 for _ in G]
  for B,sign in terms:
   a=[[-sum(x*y for x,y in zip(w,col)) for col in zip(*rows)] for rows in zip(*B)]
   A=a; neg=0
   while A:
    t=A[0][0];neg+=int(t<0)
    if not t:return (1e10,)
    A=[[x-y*row[0]/t for x,y in zip(row[1:],A[0][1:])] for row in A[1:]]
   if neg!=int(sign<0):return (1e10,)
   det,R=inverse(a)
   if det*sign<=0:return (1e10,)
   f-=mu*log(abs(det))
   if full:
    L=[mul(R,m) for m in B]
    for i,m in enumerate(L):
     G[i]+=mu*sum(row[j] for j,row in enumerate(m))
     for j in range(i+1):H[i][j]+=mu*tr(m,L[j])
  for i in (0,1,6,7):
   j=i+2;k=i+4
   det,R=inverse([[1+w[i],w[k]],[w[k],1+w[j]]])
   if det<=0 or w[i]<=-1:return (1e10,)
   P=[[p[i],p[k]/2],[p[k]/2,p[j]]]
   f+=tr(P,R)-p[i]-p[j]
   D=mul(mul(R,P),R)
   E=[(i,[[1,0],[0,0]]),(j,[[0,0],[0,1]]),(k,[[0,1],[1,0]])]
   for u,U in E:
    G[u]-=tr(D,U)
    for v,T in E:
     if u>=v:H[u][v]+=2*tr(mul(D,U),mul(R,T))
  return f,G,[[H[max(i,j)][min(i,j)] for i in range(14)] for j in range(14)]
 seed=solve(d,r,1200)
 w=[x*.015 for x in seed[3]+[seed[2]+.00001]]
 for mu in [1e-5,1e-6,1e-7,1e-8,1e-9]:
  for _ in range(20):
   f,G,H=cost(w,mu)
   step=mul(inverse(H)[1],[[x] for x in G])
   for l in range(30):
    y=[x-t[0]*.5**l for x,t in zip(w,step)]
    if cost(y,mu,False)[0]<f:break
   else:break
   w=y
 return cost(w,0)[0],w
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
from fractions import Fraction as F
from itertools import product
def inertia(a):
 n=0
 while a:
  t=a[0][0]
  assert t
  n+=int(t<0)
  a=[[x-y*row[0]/t for x,y in zip(row[1:],a[0][1:])] for row in a[1:]]
 return n
w=[F(x,10**7) for x in [-926458,280768,-200631,-90965,-756419,101313,-964058,-1679406,-712202,-527685,-714815,-1153373,49383]]
z=w[:]
for i in (0,1,6,7):
 j=i+2;k=i+4
 a,b,c=1+w[i],1+w[j],w[k]
 t=a*b-c*c
 assert t>0 and a>0
 z[i],z[j],z[k]=b/t-1,a/t-1,-c/t
def check(e,C,L):
 for signs in product((-e,0,e),repeat=5):
  A=[F(x,100) for x in (99,95,85,99,70)]
  B=[(x+y)**2 if y else x*x-e*e for x,y in zip(A,signs)]
  U=[x+y for x,y in zip(A,signs)]
  for g,b in enumerate(blocks(U[:4],U[4],B[:4],B[4])):
   def mat(w,k=0):
    return [[sum(x*y for x,y in zip(w[:12]+[w[12]*k],u)) for u in zip(*row)] for row in zip(*b)]
   for k in ([-1,1] if g<3 else [0]):
    a=mat(w,k)
    if inertia([[(C if i==j else 0)-x for j,x in enumerate(row)] for i,row in enumerate(a)])!=int(g==0 and k==1):return 'null'
   if not g:
    v=[6,5,6,0]
    if sum(x*y*t for x,row in zip(v,mat(z)) for y,t in zip(v,row))/194>=-L:return 'target'
 return 'pass'
C=F(9,10000)
L=F(6,10000)
assert check(F(1,1000),C,L)=='pass'
assert (1+C/2)*(1-L)<1-F(15,100000)
from math import factorial
assert sum(F(6**i,factorial(i)) for i in range(16))>400
print('243 rational Bernstein controls passed. Per-shot reciprocal < 0.99985. N = 40000.')
