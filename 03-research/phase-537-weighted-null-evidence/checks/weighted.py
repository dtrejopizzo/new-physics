from fractions import Fraction as F
from math import comb
from functools import lru_cache
s=F(16,25)**2*F(9,10)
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
def informative(m,f,k):
    c=m-f-k
    if c<0: return 0
    r=m-f
    return comb(m,f)*22**f*sum(comb(r,i)*comb(r-i,j)*243**(i+j)*492**(r-i-j)
        for i in range(c+1) for j in range(c+1))
@lru_cache(None)
def mix(m,f):
    k,u=threshold(m)
    assert 0<=u<65536
    return (65536-u)*informative(m,f,k)+u*informative(m,f,k-1)
@lru_cache(None)
def null(l,g):
    return comb(l,g)*22**g*978**(l-g)
def power(p):
    # q, u, v are masses of retained informative, null and erased
    q,u,v=s*p,s*(1-p),1-s
    D=q.denominator*u.denominator*v.denominator
    Q,U,V=[int(x*D) for x in (q,u,v)]
    assert Q+U+V==D
    lam=F(1,32)
    a,b,c=[(lam+(1-lam)*x)/F(10013,10000) for x in (1/p,1/(1-p),0)]
    G=a.denominator*b.denominator*c.denominator
    A,B,C=[int(x*G) for x in (a,b,c)]
    total=0
    for m in range(20,71):
        for l in range(1,24):
            r=m+l
            z=sum(mix(m,f)*null(l,g) for f in range(5) for g in range(min(l,4)+1)
                  if A**(m-f)*B**(l-g)*C**(f+g)>=5000*G**r)
            total+=z*comb(130,m)*comb(130-m,l)*Q**m*U**l*(1000*V)**(130-r)
    return F(total,65536*(1000*D)**130)
err=F(638,10**6)
assert 1+2*err<F(10013,10000)
assert F(494776,10**6)-err>F(492,1000)
assert (1+F(494776,10**6)-F(22,1000))/2-err>F(735,1000)
for m in range(131):
    k,u=threshold(m)
    assert 2*max(m-k+1,0)<=m
for p in [F(4,5),F(7,8),F(9,10)]:
    result=power(p)
    if p==F(7,8): assert result>F(29228,100000)
    print(p,int(result*10**6),"availability ppm floored")
