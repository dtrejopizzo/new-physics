from fractions import Fraction as F
from math import comb
R=F(45,100)
def moment(n):
 return sum(12*(-1)**j*(comb(2,j)-comb(5,j))/(F(n+2*j+2)) for j in range(6))
M=sum(R**n*moment(n) for n in range(24))+R**24/(1-R)
assert moment(0)==1 and M<F(1362,1000)
eta=F(999,1000)
def params(t,x,h):
 d=eta-t-x
 k=t*d
 b=k/2+h*(t+d+h)
 c=1-t-d-2*h+b
 p=1-b-c
 return d,k,b,c,p
def ceiling(t,x,h):
 d,k,b,c,p=params(t,x,h)
 f=k*k*(1/b+1/c)/4+(t+k)**2/(2*(p+d))+(t-k)**2/(2*(p-d))
 u=t*t/p
 v=t**4*(1/(p*p+d*d)+1/(p*p-d*d))/2
 return max((f*f+2*f*u+v).h,(2*f*u+2*v).h,(4*v).h)/2
def rows(t,x,h):
 d,k,b,c,p=params(t,x,h)
 m=[b,c,p]
 w=[-k/2,-k/2,k]
 return [(m[i]*m[j],w[i]*w[j],0) for i in range(3) for j in range(3) if i+j<4]+[((p*p+3*d*d)/4,(k*k+t*t)/4,0),((p*p-d*d)/4,(k*k-t*t)/4,0)]+[((p*p-d*d)/4,k*k/4,t*t/4)]*2

class I:
 def __init__(self,l,h=None):
  self.l,self.h=l,l if h is None else h
 def __add__(self,b):
  b=box(b)
  return I(self.l+b.l,self.h+b.h)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l)
 def __sub__(self,b):return self+-b
 def __rsub__(self,b):return -self+b
 def __mul__(self,b):
  b=box(b)
  z=[i*j for i in (self.l,self.h) for j in (b.l,b.h)]
  return I(min(z),max(z))
 __rmul__=__mul__
 def __truediv__(self,b):
  b=box(b)
  assert b.l>0
  return self*I(F(1)/b.h,F(1)/b.l)
 def __rtruediv__(self,b):return box(b)/self
 def __pow__(self,n):
  if n==4:return (self*self)*(self*self)
  assert n==2
  return self*self
def box(x):return x if isinstance(x,I) else I(x)
T=F(11,100)
nom=rows(T,0,0)
G=sum((a*a+b*b)/p for p,a,b in nom)
S=0
risk=0
N=511
cost=550
tries=22
success=F(999,1000)**cost
tail=1-success
mu=sum(success*tail**(i-1)/(100000-i*cost) for i in range(1,tries+1))
# rational upper bounds to avoid high powers in inner loop
mu=F(mu*10**12//1+1,10**12)
fail=F(tail**tries*10**12//1+1,10**12)
m=9
D=2**m
assert D==N+1
# upward first-order bound, and exact binary carry weights
def carry(j):
 return j^(j+1)
assert all(carry(j)==2*((j+1)&(-j-1))-1 for j in range(D-1))
vis=1-F(1,1000000)
weights=[F(1,2**(l+1)) for l in range(m-1)]+[F(1,2**(m-1))]
assert sum(weights)==1 and sum(w*(2**(l+1)-1) for l,w in enumerate(weights))==m
chord=F(22,7)**2/D**2+2*m*(1-vis)
bad=I(F(0),F(1,100))
for i in range(-20,20):
 t=I(T+F(i,40000),T+F(i+1,40000))
 for j in range(10):
  x=I(F(j,100000),F(j+1,100000))
  h=I(F(0),x.h)
  out=rows(t,x,h)
  V=L=0
  for idx,((p,a,b),(q,c,e)) in enumerate(zip(nom,out)):
   if idx>=8:
    r,u,v=out[idx^1]
    q,c,e=q+bad*(r-q),c+bad*(u-c),e+bad*(-v-e)
   assert q.l>0
   V+=q*((a*a+b*b)/(p*p))
   L+=(a*c+b*e)/p

  scale=L/G
  assert scale.l>0
  bias=max(abs(scale.l-1),abs(scale.h-1))
  risk=max(risk,16*V.h*mu/G**2+2*(bias**2+scale.h*chord)+2*fail)
  if i==0:S=max(S,ceiling(t,x,h))
print(mu,fail,success*10000//1,risk*10**8//1+1,16*10**8/(100000*S*M+48/R**2)//1)
print(chord)
assert 16/(100000*S*M+48/R**2)>F(1006,100000)
assert tries*cost<100000 and 2*(N+1)==1024
assert F(2,201)<F(1001,100000)<F(2,199)
assert risk<F(10051,10**6)
# Sylvester criterion on 2I minus the weighted adjacency minus threshold I
def floor_test(r,loss):
 unit=10**24
 diag=(2-loss)*unit
 assert diag.denominator==1
 diag=int(diag)
 pivot=diag
 for j in range(D-1):
  w=r**(2*carry(j))
  pivot=diag-(unit**2*w.numerator+pivot*w.denominator-1)//(pivot*w.denominator)
  if pivot<=0:return False
 return True
for s in (F(999,1000),vis):
 lo,hi=0,100000
 while hi-lo>1:
  z=(lo+hi)//2
  if floor_test(s,F(z,10**6)):lo=z
  else:hi=z
 print(s,lo)
assert floor_test(F(999,1000),F(12556,10**6))
assert floor_test(vis,F(55,10**6))
assert chord<F(56,10**6)
