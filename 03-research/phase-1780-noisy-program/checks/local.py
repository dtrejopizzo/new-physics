from fractions import Fraction as F
from math import factorial as fac,isqrt
def lo(x):
    return F(isqrt(int(x*10**24)),10**12)
def atan(q,k):
    return sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(k))
pi=16*atan(5,12)-4*atan(239,5)
assert pi>F(314159,100000)
def edge(n,m):
    if m<0:return 0
    k=(m+n+1)//2
    a=pi*F(fac(2*k),4**k*fac(k))**2/(fac(m)*fac(n))
    return a*F(2,m+n+2)**(m+n+2)*(m+1)**(m+1)*(n+1)**(n+1)
bins=128
h=(1-F(3,100)**2/2)*(1-F(22,7)**2/(6*bins*bins))
def score(N,p,v,q):
    cost=F(120,2**16)
    w=p*sum((p*q)**k for k in range(N))/sum(q**k for k in range(N+1))
    for n in range(16):
        t=F(0)
        if n<12:
            t=v*h*(lo(n*edge(n,n-1))+lo((n+1)*edge(n,n+1)))*lo(F(q,2))
        r=min(t,5)
        cost+=(2*n+1-w*r*(2*t-r))/2**(n+1)
    return cost
for N in (1,2,3,4,6,8):
    for p,v in [(F(99,100),F(98,100)),(F(999,1000),F(999,1000))]:
        risk,q=min((score(N,p,v,q),q) for q in range(1,19))
        print(N,p,v,q,'upper ppm',-int(-risk*10**6//1))
eta=F(1,4000)
for N,q in [(2,5),(3,4),(4,3)]:
    cost=score(N,F(99,100),F(98,100),q)
    assert cost<F(81,100)
    d=eta*(5*F(3,2)+3)
    total=cost+2*F(9,10)*d+d*d+F(56,10000)
    lower=sum(F(2*n+1,2**(n+1)) for n in range(12))*F(1,4)
    assert total<lower
    print(N,'noisy upper ppm',-int(-total*10**6//1),'common classical lower ppm',int(lower*10**6))
assert lower+F(3,16)>F(3,4)
assert 20000*(4+1)==100000
