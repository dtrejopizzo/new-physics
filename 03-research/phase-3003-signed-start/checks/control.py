from fractions import Fraction as Q
from math import comb,isqrt
n=85
K=(Q(98,100)*Q(9802,10000))**2/2
M=Q(98,100)**2
N=50000*Q(97,100)**4/4
g=Q(12,13)
# Matrix of coefficients in (1+t)^i(1-t)^(n-i).
F=[[comb(n,i)*sum((-1)**(j-u)*comb(i,u)*comb(n-i,j-u) for u in range(j+1)) for j in range(n+1)] for i in range(n+1)]
def integral(i,j):
 if i%2 or j%2:return Q(0)
 return Q(comb(i,i//2)*comb(j,j//2),2**(i+j)*comb((i+j)//2,i//2))
def block(a,b):
 B=[[integral(i+a,j+b)*K**((i+j)//2)/4**n for j in range(n+1)] for i in range(n+1)]
 D=1
 from math import gcd
 for row in B:
  for v in row:D=D*v.denominator//gcd(D,v.denominator)
 B=[[int(v*D) for v in row] for row in B]
 T=[[sum(x*y for x,y in zip(l,r)) for r in zip(*B)] for l in F]
 return [[Q(sum(x*y for x,y in zip(l,r)),D) for r in F] for l in T]
A,B,C=block(1,0),block(2,0),block(1,1)
m=Q(0);r=Q(0)
for i in range(n+1):
 for j in range(n+1):
  x,y=2*i-n,2*j-n
  d=x*x+y*y
  u=2*x*A[i][j]
  assert u>=0
  m+=u*isqrt(K*10**36//d)/10**18
  r+=2*(x*x*B[i][j]+x*y*C[i][j])/d
L=N-4*n-19
gain=Q(0)
for j in range((n-1)//2):
 h=sum(comb(j,i)*(-K)**i*integral(2*i+2,0) for i in range(j+1))
 gain+=(n-1-2*j)*K*Q(comb(2*j,j),4**j)*h
pilot=4*gain/Q(680,1000)
print('pilot',int(pilot*1000),'min c',int((2*(g*N-pilot)/L/m-1)*10**6))
m0=Q(98860,100000)
delta=Q(1,10**14)
R=1/L+(N+680+19**2)/(9000*L**2)+delta
c=Q(893,1000)
s=1-c*c
var=r-m0*m0
u=2*(1/K-m0*m0)*R
v=2*(1/K-c*c*m0*m0)*R
def cost(v,w):return v*w/(v+w)
a=cost(u,var)+u/(M*s*m0*m0)+(1-r)*var/(m0*m0)
b=cost(v/c**2,var)+cost(v/s,1-r)
lower=1/(1+N*K*(1-g*g)/(2*(1-K*g*g)))
assert K<Q(680,1000)**2
assert (N-9600)**2*2/50000>80 and 2*130**2/600>55
assert 3*Q(1,2**55)<delta
assert m>m0 and 0<var<1 and r<1
assert pilot-600*delta+L*m0*(1+c)/2>g*N
assert max(a,b)+delta<Q(1361,10**6)<Q(85,100)*Q(1604,10**6)<Q(85,100)*lower
print('upper A,B and lower in billionths (floors)',*[int(z*10**9) for z in (a+delta,b+delta,lower)])
print('margin per expected sign in millionths of k',int(((pilot-600*delta+L*m0*(1+c)/2)/N-g)*10**6))
