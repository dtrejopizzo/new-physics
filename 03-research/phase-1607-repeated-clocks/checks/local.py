from fractions import Fraction as F
from math import factorial,comb
# Machin, alternating remainders
def atan(n):
 return sum(F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(24))
P=16*atan(5)-4*atan(239)
assert F(3141592653589793,10**15)<P-F(4,49*239**49)
assert P+F(16,49*5**49)<F(3141592653589794,10**15)
M=4096
U=10**15
pi=3141592653589793
D=512
# sin on a quarter circle, fixed point powers
def quarter(i):
 x=pi*i//M
 a=x
 y=0
 for k in range(13):
  y+=(-1)**k*(a//factorial(2*k+1))
  a=a*x*x//(U*U)
 return y
assert sum(3**k//1*F(1,factorial(2*k+1)) for k in range(13))<10
assert F(2**27,factorial(27))<F(1,U)
table=[quarter(i) for i in range(M//2+1)]
def sine(i):
 i%=2*M
 j=i%M
 return (1 if i<M else -1)*table[min(j,M-j)]
r=F(999,1000)
powers=[int(U*r**j) for j in range(D)]
A=[sum(powers[j^(j+h)] for j in range(D-h))//D for h in range(1,D)]
def tail(k):
 s=sum(a*sine(k*h)//(U*h) for h,a in enumerate(A,1))
 # absolute error in scaled sum < 100*D
 s-=100*D
 return min(F(1),1-F(k,M)-F(2*s,pi+int(s>0)))
def trial(count):
 bound=F(0)
 last=0
 prob=F(1)
 for k in range(1,M//2+1):
  sq=min(F(4),F(2*k*(pi+1),M*U)**2)
  bound+=(sq-last)*prob
  last=sq
  if sq==4:break
  q=tail(k)
  assert 0<=q<=1
  prob=sum(comb(count,j)*q**j*(1-q)**(count-j) for j in range(count//2+1,count+1))
 return bound
for k in (5,):
 v=trial(k)
 print(k,'conditional chord upper billionths',v*10**9//1+1)
s=r**550
n=32
fail=sum(comb(n,j)*s**j*(1-s)**(n-j) for j in range(5))
print('failure billionths',fail*10**9//1+1)
# 32 random offset bits, output lattice has D * 2^24 points
Q=D*2**32
digital=v+F(126*D,Q)+F(51,Q)
assert fail<F(16,10**8)
assert digital+4*fail<F(458,10**6)
assert 32*550==17600
print('unconditional digital upper billionths',(digital+4*fail)*10**9//1+1)

# Expected reciprocal signal sample size on successful histories
mu=sum(F(comb(i-1,4),100000-i*550)*s**5*(1-s)**(i-5) for i in range(5,n+1))
mu=F(mu*10**12//1+1,10**12)
fail=F(16,10**8)
chord=F(457,10**6)
assert digital<chord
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
risk=0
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

print('total disk upper billionths',risk*10**9//1+1)
assert risk<F(11234,10**6)
# infinite binary path: delete edges crossing length 4096 cells
scale=10**18
weights=[scale]
for i in range(8191):
 weights.append((999*weights[-1]+999)//1000)
def test(b):
 diag=2*scale-b*10**12
 pivot=diag
 for j in range(4095):
  pivot=diag-(weights[j^(j+1)]**2+pivot-1)//pivot
  if pivot<=0:return False
 return True
lo,hi=0,20000
while hi-lo>1:
 m=(hi+lo)//2
 if test(m):lo=m
 else:hi=m
print('one word floor millionths',lo-(weights[-1]+10**12-1)//10**12)
assert test(lo) and lo-(weights[-1]+10**12-1)//10**12>=12277
