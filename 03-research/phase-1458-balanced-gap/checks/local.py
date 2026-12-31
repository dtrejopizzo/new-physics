from fractions import Fraction as Q
from math import comb,isqrt
f=Q(2,5)**16/16
total=0
def eig(n,k):
    A=Q(32+n+4*k,5)+Q(4*k*k,5*n)
    B=Q(4*k*(n-k),5*n*(n-1))
    b=Q(2*n+4*k,5*n)
    sq=4*b**2*Q(k*(n-k),n-1)/(A+B)**2
    low=isqrt(sq*10**16//1)
    return Q(low,10**8),Q(low+1,10**8)
for n in range(4,17,2):
    t,T=eig(n,1)
    u,U=eig(n,2)
    assert 0<t<T<u<U<1
    h=isqrt(comb(n,2)-1)+1
    c=Q(n-2,4)
    b=Q(n-2,2)+Q(n*n,n-2)
    double=Q(2,5*(17-n))
    best=0
    for j in range(1,100):
        r=min(t,u-T,1-T)*j/100
        cost=min(Q(2,5)*((2*t-r)**2-r**2)/b,
                 double*(1-T-r)**2,
                 Q(32+n,5)*(t-r)**2/h,
                 Q(n-2,5)*(u-T-r)**2/h)
        val=min(Q(2,5)*r**2,c*cost)
        best=max(best,val)
    term=2*comb(8,n//2)**2*f*best
    print(n,term*10**12//1)
    total+=term
print('total floor trillionths',total*10**12//1)
assert total>Q(105174,10**12)
gap=total+Q(42333,10**12)
assert gap>Q(147507,10**12)
def count(p,q):
    n=p+q
    if min(p,q)==0:
        return 0
    bits=(n-1).bit_length()
    for k in range(n+1):
        equiv=[s for s in range(n+1) if (s-k)%2**bits==0]
        assert equiv==[k] or equiv==[0,n]
    return sum(i%(2**(b+1))!=0 for b in range(bits) for r in (p,q) for i in range(1,r+1))
N=max(32+sum(r*(r+1)-2 for r in (p,q) if r)+count(p,q)
      for p in range(9) for q in range(9))
assert N==222
assert 4*(N*Q(8,10**7))**2<gap
assert 4*(37*Q(5,10**6))**2<gap
print('combined floor trillionths',gap*10**12//1)
print('pair count',N)
assert 4*(68*Q(28,10**7))**2<gap
print('interaction windows',1+2*7+4,'error multiplier',32+2*14+2*4)
