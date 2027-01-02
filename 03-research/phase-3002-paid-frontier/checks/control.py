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
print('m,r,c min',int(m*10**9),int(r*10**9),int((2*g*N/L/m-1)*10**9))
m0=Q(98860,100000); c=Q(9301,10000)
assert m>=m0 and L*m0*(1+c)/2>=g*N
assert 0<r<1
var=r-m0*m0
s=1-c*c
R=1/L+(N+680+19**2)/(9000*L**2)+Q(1,10**14)
a=2*(1/K-m0*m0)*(1+1/(M*s*m0*m0))*R+(1-r)*var/(m0*m0)
b=2*(1/K-c*c*m0*m0)*(1/(c*c)+1/s)*R
W=N-4*n
t=g*N/W
J=2*n*Q(27,100)+W*K*(1-t*t)/(2*(1-K*t*t))
J2=2*n*K+W*K*(1-t*t)/(2*(1-K*t*t))
for v in (a,b,1/(J+1),1/(J2+1)):print(int(v*10**9))
sh=Q(93,100)
b2=2*(1/K-c*c*m0*m0)*(1/(c*c)+sh*sh/s)*R+(1-sh)**2*(1-r)
print('shrunken B billionths',int(b2*10**9))
assert (N-9600)**2*2/50000>80 and 2*130**2/600>55
assert 3*Q(1,2**55)<Q(1,10**14)
assert max(a,b2)+Q(1,10**14)<Q(201,100000)
assert 1/(J2+1)>Q(210,100000)
delta=Q(1,10**14)
W=N-340+340*delta
t=g*N/W
J=170*K+W*K*(1-t*t)/(2*(1-K*t*t))
assert max(a,b2)+delta<Q(1985,10**6)
assert 1/(1+J)>Q(2103,10**6)
assert 1/(1+N*K*(1-g*g)/(2*(1-K*g*g)))<Q(161,100000)
print('certified full < .001985 vs restricted compressed > .002103')
