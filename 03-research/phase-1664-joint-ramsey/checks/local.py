from fractions import Fraction as F
from math import comb
H=F(3,5)
J=F(1324273973,1536000000)
for k in range(4,8):
 u=F(k-1,k)
 peak=H*u**(k-1)
 if k<7:
  for i in range(2000):
   l,r=F(i,2000),F(i+1,2000)
   peak=max(peak,(1-l/k)**(k-2)*r*(H+(1-H-l)/k))
 else:
  peak=(H+(1-H)/k)*u**(k-1)
 print(k,-(-(H+peak)*10**6//1))
 assert H+peak<J
class P(tuple):
 def __add__(self,b):
  if isinstance(b,int):b=(b,)
  c=[0]*max(len(self),len(b))
  for v in (self,b):
   for i,x in enumerate(v):c[i]+=x
  return P(c)
 __radd__=__add__
 def __mul__(self,b):
  if isinstance(b,int):b=(b,)
  c=[0]*(len(self)+len(b)-1)
  for i,x in enumerate(self):
   for j,y in enumerate(b):c[i+j]+=x*y
  return P(c)
 __rmul__=__mul__
 def __neg__(self):return self*(-1)
 def __sub__(self,b):return self+(-b)
 def __rsub__(self,b):return (-self)+b
x=P([0,1])
T=16*x*x*x*x*x-20*x*x*x+5*x
U=16*x*x*x*x-12*x*x+1
V=4*x*x-1
w=1-x*x
p=6+4*(4*x*x*x-3*x)
q=12-p
D=16*p*q
A=B=C=P([0])
for a,b,m in [(T,U,4*p*q),(4+5*(4*x*x*x-3*x)+T,3*V+U,q),(-4+5*(4*x*x*x-3*x)+T,3*V+U,p)]:
 A=A+a*a*m
 B=B+b*b*m
 C=C+a*b*m
# compare with .23
f=23*D*D*D-100*w*(B*A*A+2*C*C*A)+25*w*U*U*(D*D-A*A)*D
n=len(f)-1
def certify(l,r,depth):
 # power coefficients on [l,r] scaled by 2^(n*depth)
 c=[sum(f[j]*comb(j,i)*l**(j-i)*(r-l)**i*2**((n-j)*depth) for j in range(i,n+1)) for i in range(n+1)]
 if all(sum(c[i]*comb(n-i,k-i) for i in range(k+1))>0 for k in range(n+1)):return 1
 assert depth<15
 return certify(2*l,l+r,depth+1)+certify(l+r,2*r,depth+1)
print('triples',n,certify(-1,1,0))
