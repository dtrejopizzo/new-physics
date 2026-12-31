from fractions import Fraction as F
from math import comb,factorial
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
from math import isqrt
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
varmax=0
# bound coarse residual angle via two oriented half-planes
a0=F(1095,10000)
v0=F(1107,10000)
# tail beyond pi/2, Bernstein exponent and positive exponential series
def expneg(x):
 return 1/sum(x**j/factorial(j) for j in range(32))
# E residual moments via sin(angle)>=2 angle/pi on [0,pi/2]
rate=1200*a0**2*F(7,11)**2/(2*(v0+F(10,9)*a0/3))
def momentBound(j):
 return 2*factorial(j)/rate**j+F(22,7)**(2*j)*expneg(rate*F(3,2)**2)
phase=v0/(12000*T*T)+momentBound(3)/18+2*F(1,220)**2*momentBound(1)

for i in range(-20,20):
 t=I(T+F(i,40000),T+F(i+1,40000))
 for j in range(10):
  x=I(F(j,100000),F(j+1,100000))
  h=I(F(0),x.h)
  out=rows(t,x,h)
  V=L=H=0
  for idx,((p,a,b),(q,c,e)) in enumerate(zip(nom,out)):
   assert q.l>0
   V+=q*((a*a+b*b)/(p*p))
   L+=(a*c+b*e)/p

  a=L/G
  bias=max(abs(a.l-1),abs(a.h-1))
  risk=max(risk,16*V.h/(85600*G**2)+2*(bias**2+a.h*phase))
  if i==0:S=max(S,ceiling(t,x,h))
  varmax=max(varmax,16*V.h/L.l**2)
  d,k,b,c,p=params(t,x,h)
  assert d.l-t.h>F(77,100) and k.l>F(97,1000)
  assert (b+c).h<F(1,10)
  assert 2*d.h/(k.l*(d.l-t.h))<24
print('phase, risk up millionths',phase*10**6//1+1,risk*10**6//1+1)
print('signal variance up, oracle down',varmax//1+1,16/S//1)
assert risk<F(131,10000) and 2400+12000+85600==100000
assert varmax<963 and 16/S>1610
assert 963+2*24**2*F(5,100)+4*24*F(1,10)<1031
assert 2*(v0/a0**2+27**2*F(12,10000))<21
assert F(1031*8,7)+21*8<1347
assert sum(a*(1 if j>=8 else 0)/p*(1 if j==8 else -1) for j,(p,a,b) in enumerate(nom) if j<=9)>0
assert sum(a*(a if j<8 else T*T*F(889,1000)**2/4)/p for j,(p,a,b) in enumerate(nom))>0
