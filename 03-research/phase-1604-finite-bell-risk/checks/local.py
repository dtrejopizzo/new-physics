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
mg=0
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
   sign=-1 if idx==11 else 1
   z=F(999,1000)*(a+sign*b)/p
   r=(1-z)/(1+z)
   w=F(isqrt(r.numerator*10**20//r.denominator),10**10)
   assert w>0
   H+=((q+c+sign*e)*w+(q-c-sign*e)/w)/2
  mg=max(mg,H.h)
  bias=L/G-1
  risk=max(risk,16*V.h/(98600*G**2)+2*max(abs(bias.l),abs(bias.h))**2)
  if i==0:S=max(S,ceiling(t,x,h))
print('G S mgf upper lower',G*10**7//1,S*10**7//1+1,mg*10**7//1+1,risk*10**7//1+1,16*10**7/(100000*S*M+48/R**2)//1)
assert mg<F(989,1000)
assert risk+8*F(989,1000)**1400<F(987,100000)
assert 16/(100000*S*M+48/R**2)>F(1006,100000)
assert 98600+1400==100000
