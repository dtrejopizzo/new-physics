from fractions import Fraction as F
from math import comb
from functools import lru_cache

def threshold(n):
    z=0
    for i in range(n,-1,-1):
        z+=comb(n,i)*501**i*499**(n-i)
        if z*10000>24*1000**n:
            atom=comb(n,i)*501**i*499**(n-i)
            u=(24*1000**n-10000*(z-atom))*65536//(10000*atom)
            assert 0<=u<65536
            assert 10000*((z-atom)*65536+u*atom)<=24*1000**n*65536
            return i+1,u
    raise AssertionError
@lru_cache(None)
def informative(m,f,k,b):
    c=m-f-k
    if c<0: return 0
    r=m-f
    return comb(m,f)*(22+b)**f*sum(comb(r,i)*comb(r-i,j)*243**(i+j)*(492-b)**(r-i-j)
        for i in range(c+1) for j in range(c+1))
@lru_cache(None)
def mix(m,f,b):
    k,u=threshold(m)
    assert 0<=u<65536
    return (65536-u)*informative(m,f,k,b)+u*informative(m,f,k-1,b)
@lru_cache(None)
def null(l,g,b):
    return comb(l,g)*(22+b)**g*(978-b)**(l-g)
def votes(n,b):
    p=F(7,8)
    lam=F(1,32)
    a,w,c=[(lam+(1-lam)*x)/F(10013,10000) for x in (1/p,1/(1-p),0)]
    G=a.denominator*w.denominator*c.denominator
    A,B,C=[int(x*G) for x in (a,w,c)]
    total=0
    for m in range(n+1):
        l=n-m
        z=sum(mix(m,f,b)*null(l,g,b) for f in range(min(m,7)+1) for g in range(min(l,7)+1)
              if A**(m-f)*B**(l-g)*C**(f+g)>=5000*G**n)
        total+=z*comb(n,m)*7**m
    return F(total,65536*8000**n)
def short(n,h):
    return sum(comb(130,i)*h**i*(1-h)**(130-i) for i in range(n))
for n,h in [(44,F(4,5)**4),(48,F(4,5)**4),(60,F(1,2)),(80,F(7,10)),(100,F(17,20))]:
    fill=1-short(n,h)
    print('quota',n,'h',h,'fill floor ppm',int(fill*10**6))
    assert 3*n*255<=99450
    for b in (10,20,100):
        q=votes(n,b)*fill
        print('loss per thousand',b,'availability floor ppm',int(q*10**6))
        if (n,b)==(48,10): assert q>F(18,100)
        if (n,b)==(80,20): assert q>F(5,10)
