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
assert max(sum(map(abs,a)) for a in co)<10000*S
H=10**48
assert 10000*F(33**180,fac(180))<F(1,10**22)
mom=[[int(H*sum(x*(-1)**((n-j)//2)/(n+j+1) for j,x in enumerate(a) if (n+j)%2==0)/S) for n in range(180)] for a in co]
def wave(m,u):
 v=0
 for n in range(179,-1,-1):
    v=m[n]+v*u//((n+1)*H)
 return v*Q//H
def dot(a,b):return [a*a//Q,b*b//Q,a*b//Q]
def score(m):
 a,b,c=m
 return isqrt(max(0,(a*b-c*c)*Q//(a+b)))
def upper(g):return [int(Q*x)+(10000 if i<2 else 0) for i,x in enumerate(g)]
R=upper(G)
p0=int(p*H)
best=[0,0]
for h in range(-2000,2001):
 T=[0]*3
 K=[[0]*3 for t in range(26)]
 for k in range(1,9):
    u=h*H//100
    r=k*p0//2
    a,b=[(wave(m,u+r)+(-1)**(k+1)*wave(m,u-r))*707106781186547//Q for m in mom]
    X=dot(a,b)
    for i in range(3):
        T[i]+=X[i]
        for t in range(1,26):
            K[t][i]+=X[i]*100000//(100000+t*(986*k*k-4690))
    if k==2:best[0]=max(best[0],score([x+y for x,y in zip(T,[10000,10000,0])]))
 def val(t):
    return score([x+(y-z)*100000//(100000+t*(986*81-4690))+e for x,y,z,e in zip(K[t],R,T,[100000,100000,0])])
 best[1]=max(best[1],min(val(t) for t in range(1,26)))
print('grid upper units 1e-15',*best)
for x,c in zip(best,[F(138,1000),F(193,1000)]):
    assert F(x,Q)+F(25,10000)+F(1,10**12)<c
    assert (7*F(1,2)+F(44,10))/80<c
    I=F(8,5)*c*c
    assert max(F(48,100)**2/(1-F(168,1000)**2),F(32,100)**2/(1-F(752,1000)**2))<F(238,1000)
    risk=1/(81+90000*F(238,1000)*I)
    print('information upper millionths',int(I*10**6)+1,'risk lower billionths',int(risk*10**9))
    if c==F(138,1000):
        factor=F(1,39600)+(1+F(7,16)+F(7,16)**2)/50400
        assert factor/(F(16,25)*I)>F(29,10000)
