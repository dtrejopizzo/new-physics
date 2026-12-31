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
 # Real score norm-squared ceiling E||u||^2 for either design
 L=max(cap,top)
 a=25000*(2*L)**4/64
 assert a<1
 bound=a/(1-a)
 z=0
 while F(z,100000)**2<bound:z+=1
 tv=F(z,100000)+F(4,10**9)
 print(T,'trace upper millionths',L*10**6//1+1,'TV upper millionths',tv*10**6//1+1,'risk lower millionths',2*(1-tv)*10**6//1)
from itertools import product
def relations(b,k):
 return [w for w in product((-1,0,1),repeat=b) if any(w) and all(sum(w[i]*i**j for i in range(b))==0 for j in range(k+1))]
for k in range(4):
 for b in range(2,14):
  W=relations(b,k)
  if W:
   print(k,b,min(sum(map(abs,w)) for w in W),W[0])
   break
assert len(relations(4,1))==2
assert tv<F(24,1000)
