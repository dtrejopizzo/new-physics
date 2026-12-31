from fractions import Fraction as R
from math import comb,factorial,isqrt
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

t=p*q
Z=16*t
M=B=C=D=F=G=P([0])
for a,b,h,j,m in [(T,U,P([1]),t,4),(4+5*(4*x*x*x-3*x)+T,3*V+U,p,q,1),(-4+5*(4*x*x*x-3*x)+T,3*V+U,q,p,1)]:
 d=h*h-a*a
 M=M+d*j*m
 B=B+b*b*j*m
 C=C+a*b*j*m
 D=D+a*a*d*j*j*j*m
 F=F+a*b*d*j*j*j*m
 G=G+a*a*d*d*j*j*j*j*j*m
def certify(l,r,depth):
 # power coefficients on [l,r] scaled by 2^(n*depth)
 c=[sum(f[j]*comb(j,i)*l**(j-i)*(r-l)**i*2**((n-j)*depth) for j in range(i,n+1)) for i in range(n+1)]
 if all(sum(c[i]*comb(n-i,k-i) for i in range(k+1))>=0 for k in range(n+1)):return 1
 assert depth<15
 return certify(2*l,l+r,depth+1)+certify(l+r,2*r,depth+1)

for f in [(6*Z+5*M)*D-10*w*C*C*t*t,(M-w*B)*D*D+2*w*C*D*F-w*C*C*G]:
 n=len(f)-1
 print(n,certify(-1,1,0))
H=R(3,5)
e=sum(R(1,factorial(j)) for j in range(16))
def up(x):return R(isqrt(int(x*10**24))+1,10**12)
assert R(774596,1000000)**2<H
for m in range(1,7):
 r=R(m,50000)
 U=H+(up(H/e+5*r)+(1+up(H+R(1,2))-R(774596,1000000))*up(r))**2
 print(m,-(-U*10**6//1))
 if m<=4: assert U<R(832576,10**6)
