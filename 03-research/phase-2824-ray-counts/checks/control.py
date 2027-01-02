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
a,b,c=G
assert c < -pad
det2=(a+pad)*(b+pad)-(c+pad)**2
D=F(56,1000)
assert det2 < (2*D)**2
theta=F(1,100)
assert sum(F(5**k,fac(k)) for k in range(10))>100
w=288*theta**3/100
s=12*theta**2/100+2*w
guard=F(65,10**7)
eta=F(4,5)
slope=eta*(D+2*s+2*guard)
assert slope<F(449,10000)
info=slope**2/F(16,100)
R=F(35,100)
prior=(F(22,7)/R)**2
path=F(2,5)
assert path*R<=F(16,100)
def bound(n,k):
    return 1/(prior+path**2*((n-k)*info+k/(1-(path*R+F(64,100))**2)))
for n in (90000,100000):
    print('trials, lower risk billionths',n,int(10**9*bound(n,0)))
assert bound(100000,0)>F(35,10000)
target=F(2028031,10**9)
k=0
while bound(90000,k)>target:k+=1
print('necessary unrestricted shots among 90000',k)
