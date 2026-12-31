from fractions import Fraction as F
from math import factorial,comb
# Machin formula and alternating bounds
def atan(q,n):
 return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n+1))
lo=16*atan(5,13)-4*atan(239,4)
hi=16*atan(5,14)-4*atan(239,3)
# Centered coordinate in [-1,1]. Even polynomial in x^2.
def apply(v,L,n):
 out=[F(0)]*(n+1)
 for j in range(n+1):
  a=L*(-1)**j*(L/2)**(2*j)/factorial(2*j+1)
  for i in range(j+1):
   out[i]+=a*comb(2*j,2*i)*sum(c/(2*(j-i+k)+1) for k,c in enumerate(v))
 return out
def sign(z):
 L=F(z,10**10)
 v=[F(1)]
 for _ in range(4):v=apply(v,L,6)
 assert v[0]>sum(map(abs,v[1:]))
 def bounds(n,pi):
  b=apply(v,L,n)
  for i,x in enumerate(v):b[i]-=pi*x/9
  return b[0],sum(map(abs,b[1:]))
 c,r=bounds(6,lo)
 if c+r<0:return -1
 c,r=bounds(7,hi)
 if c-r>0:return 1
 raise ValueError(z)
a,b=3400000000,3600000000
assert sign(a)<0<sign(b)
while b-a>1:
 m=(a+b)//2
 if sign(m)<0:a=m
 else:b=m
print(a,b,'units of 1e-10')
