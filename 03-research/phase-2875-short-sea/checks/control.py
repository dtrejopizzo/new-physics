from fractions import Fraction as F
from math import factorial as fac,comb
S=10**22
p=F('3.1415926535897932384626433832795028841971')
def coefficients(j):
    t=[F(int(10**35*(-1)**k*(p*j/2)**(2*k)/fac(2*k)),10**35) for k in range(85)]
    m=[sum(a*F(2,2*k+i+1) for k,a in enumerate(t)) if i%2==0 else 0 for i in range(71)]
    m=[F(int(x*10**30),10**30) for x in m]
    return [int(S*p**n/fac(n)*sum(comb(n,i)*F(21,20)**(n-i)*m[i] for i in range(n+1))) for n in range(71)]
u,v,w=map(coefficients,(1,3,9))
co=[[F(7*x+24*y,25) for x,y in zip(u,w)],v]
from math import isqrt
Q=10**15
def inner(a,b):
 return sum(x*y*(-1)**((i-j)//2)/(i+j+1) for i,x in enumerate(a) for j,y in enumerate(b) if (i+j)%2==0)/S**2
G=[inner(co[i],co[j]) for i,j in [(0,0),(1,1),(0,1)]]
der=[[2*j*x for j,x in enumerate(a) if j] for a in co]
print('trace and derivative ceilings',*[int(sum(inner(a,a) for a in l)*1000)+1 for l in [co,der]])
print('gram',*[int(x*10000) for x in G])
assert sum(G[:2])<F(249,1000) and sum(inner(a,a) for a in der)<19
# Account for profile error in each Gram entry.
pad=F(1,10**14)
assert sum(G[:2])+2*pad<F(249,1000)
assert (F('.895')*F('.499')+F('.000365')*F('1.415'))**2<F('.2')
a=F(4,5)
n=0
for i in range(1,11):
 s=F(i,100);r=1-s
 for j in range(1,10):
  z=s*j/10;x=s-z;e=r-a*(1-z);T=s+a*(1-2*z)
  for d in [-s,s/3,0]:
   for v in [-z,z/2,z]:
    h=x*z/2;l=v-z*d/s
    lhs=T*(4*h/s+d*d/(s*r))-4*h-a*v*v/z-(d-a*v)**2/e
    rhs=a*((1-2*s-a*(1-2*z))*x/(s*s*e*r)*(d-s*r*l/x)**2+(1-2*z)*(4*h*z*x-s*s*l*l)/(s*z*x))
    assert lhs==rhs
    n+=1
print('formal square identities',n)
