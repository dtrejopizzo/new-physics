from fractions import Fraction as F
from math import comb,factorial
eta=F(999,1000)
def params(t,x,h):
 d=eta-t-x
 k=t*d
 b=k/2+h*(t+d+h)
 c=1-t-d-2*h+b
 p=1-b-c
 return d,k,b,c,p
def ceiling(t,x,h,F0,F1):
 global op
 d,k,b,c,p=params(t,x,h)
 f=k*k*(1/b+1/c)/4+(t+k)**2/(2*(p+d))+(t-k)**2/(2*(p-d))
 u=t*t/p
 v=t**4*(1/(p*p+d*d)+1/(p*p-d*d))/2
 op=max(op,(f*f).h/2,(f*u).h/2,v.h)
 l=k*k*(1/b+1/c)/4
 g=(t+k)**2/(2*(p+d))+(t-k)**2/(2*(p-d))
 return max((F0*(l*l+2*l*g+2*l*u)+F1*(g*g+2*g*u+v)).h,
            (F0*2*l*u+F1*(2*g*u+2*v)).h,(F1*4*v).h)/2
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
for low in [True,False]:
 T=F(8 if low else 11,100)
 fault=F(2 if low else 1,1000)

 nom=rows(T,0,0)
 G=sum((a*a+b*b)/p for p,a,b in nom)
 best=1
 top=0
 cap=op=0
 load=I(F(0),fault)
 mix=I(F(0),fault)
 for i in range(-20,20):
  t=I(T+F(i,40000),T+F(i+1,40000))
  for j in range(10):
   x=I(F(j,100000),F(j+1,100000))
   h=I(F(0),x.h)
   out=rows(t,x,h)
   V=L=H=0
   J=0
   for idx,((p,a,b),(q,c,e)) in enumerate(zip(nom,out)):
    assert q.l>0
    J+=((c*c+e*e)/q).h
    if idx>=8:
     q,c=q+load*(out[8][0]/4+out[9][0]*F(3,4)-q),c*(1-load)
     d,k,b0,c0,p0=params(t,x,h)
     q,c,e=q+mix*(p0*p0/4-q),c+mix*(k*k*(1-load)/4-c),e*(1-mix)
    else:c=c*(1-load)
    V+=q*((a*a+b*b)/(p*p))
    L+=(a*c+b*e)/p


   top=max(top,J)
   best=min(best,L.l**2/V.h)
   cap=max(cap,ceiling(t,x,h,1,1))
 N=100000
 V=16/best
 print(T,'V',V*100//1+1)
 for b in (10000,20000,25000,50000,100000):
  M=sum(2*(i//2)*(2*(i//2)-2)*(1 if i==b else 2) for i in range(1,b+1))
  n=N//b
  def variance(s):
   return (F(5,16)*16*((3*b*b+1)//4)*V*s**3+24*b*V**2*s**2+16*V**3*s+2*V**4)/(M*n)
  def bound(t):
   # first k intervals below t, then convexity
   k=100
   low=0
   for i in range(k):
    l=t*i/k
    h=t*(i+1)/k
    bias=max(l-l*l/t,h-h*h/t)
    v=variance(h)/t**2
    root=F(isqrt(v.numerator*10**12//v.denominator)+1,10**6)
    low=max(low,(root+bias)**2)
   return max(low,F(5,4)*max(variance(t)/t**2,variance(F(2))/4))+8*F(2,10**9)
  t=F(7,5)
  print(b,M,bound(t)*10000//1+1)
 for b in (25,50,100,125):
  y=b*top/4
  assert y<3
  w=N*y**4/(4*b*b*(1-y*y/9))
  assert w<1
  v=w/(1-w)
  tv=F(isqrt(v.numerator*10**12//v.denominator)+1,10**6)+F(4,10**9)
  print('floor',b,2*(1-tv)*10000//1)
