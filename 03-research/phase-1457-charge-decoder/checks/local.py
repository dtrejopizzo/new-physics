from fractions import Fraction as Q
from math import comb
def fuse(n):
    return sum(2*r for r in range(2,n+1))
def bits(p,q):
    return sum(i%(2**(b+1))!=0 for b in range((p+q).bit_length())
               for n in (p,q) for i in range(1,n+1)) if p*q else 0
cases=0
for p in range(9):
    for q in range(9):
        n=p+q
        for k in range(n+1):
            cases+=1
            w=[(l,comb(p,l)*comb(q,k-l)) for l in range(max(0,k-q),min(k,p)+1)]
            assert sum(t for l,t in w)==comb(n,k)
            if n:
                assert sum(l*t*n for l,t in w)==p*k*comb(n,k)
            if n>1:
                assert sum((n*l-p*k)**2*t*(n-1) for l,t in w)==p*q*k*(n-k)*comb(n,k)
            low=0
            for b in range(n.bit_length()):
                assert (k-low)%(2**b)==0
                low+=((k-low)//2**b%2)*2**b
            assert low==k
for n in range(2,9):
    for k in range(n+1):
        assert n*comb(n-1,k)==(n-k)*comb(n,k)
        assert n*(comb(n-1,k-1) if k else 0)==k*comb(n,k)
N=max(32+fuse(p)+fuse(q)+bits(p,q) for p in range(9) for q in range(9))
assert N==238
gap=Q(42333,10**12)
assert 4*(N*Q(4,10**7))**2<gap
print('sectors',cases,'charge pulses <=',N)
print('loss ceiling at 4e-7 rad in trillionths',4*(4*N)**2//100+1)
