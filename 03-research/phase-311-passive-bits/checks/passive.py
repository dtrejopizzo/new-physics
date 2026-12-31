from fractions import Fraction as F
from math import isqrt
def up(x):return F(isqrt(int(x*10**24))+1,10**12)
D=F(1,2*F(314,100))
b=D/36
a0=F(7,44)*(1-F(1,36))
c=up(4*D*b/3)
R=D*(F(4,45*320)+F(1,7*448*36))
T=8*up(b*R/15)+2*R
L=F(64,100)
pi0=F(314,100)
M=F(932,1000)/(108*pi0**2)
xmax=up(M)
N=100000
def bound(h):
 e=R+h*T
 d=D*b+D*e
 j=2*h*c*c+D*T+e*c
 S=c+T
 def info(q,x):
  assert 0<q<F(1,2)
  return x*x/(q*(1-q))
 # 11, 00, XOR
 best=max(info(F(1,100),F(8,100)*S+L*j),
          info(F(19,100),F(72,100)*S+L*j),
          info(F(18,100),L*(S+2*j)))
 for i in range(1000):
  # |x|/sqrt(M)
  u=F(i,1000)
  y=(u+F(1,1000))*xmax
  base=15*pi0*M*u*u/(1+up(1-u*u))
  p=max(0,base-h*y)
  q=F(9,100)+F(8,10)*p-F(8,100)*D-L*d
  q0=F(9,100)+F(8,10)*base-F(8,100)*D-L*d
  err=F(8,100)*xmax+L*(D*T+e*c)
  best=max(best,info(q0,F(72,100)*y+F(8,100)*xmax+L*j),
           info(q,max(F(72,100)*y,2*L*h*c*c)+err),
           info(F(1,10)+F(8,10)*p,F(8,10)*y))
 return best
mid=bound(F(1,4))
out=bound(F(1,2))
low=1/(N*(mid+out)/2+4*F(22,7)**2)
A=F(65,66);B=F(67,840)
c2=A*B*(1-F(64,1000)*F(3,5))**2/(9*F(22,7)**2)
var=F(18,100)+L*D*(A+B/3)
upper=(up(var/N)+F(1,N))**2/(4*L*c2)
print('Fisher ceilings millionths',int(mid*10**6)+1,int(out*10**6)+1)
print('MSE lower and upper millionths',int(low*10**6),int(upper*10**6)+1)
# Use reciprocal square-root upper directly for the carry.
safe=(up(var/(4*F(81,100)**2*c2*N)+F(1,162**2))+up(1/c2)/(2*F(81,100)*N))**2
print('Unknown symmetric flip MSE upper millionths',int(safe*10**6)+1)
assert mid<=out and low>F(1471,10**6)
assert F(18,100)+L*D<F(1,2) and F(81,100)-F(72,100)*D>F(1,2)
assert safe<F(1375,10**6) and safe<F(935,1000)*low
