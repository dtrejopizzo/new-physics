from fractions import Fraction as F
from math import comb, factorial, isqrt
# Phase 2078 windows at level six, half-width 1/16.
N=100000
for a in [1,2,3,4]:
    best=0
    for n in range(1,15):
        k=n+2
        centres=[F(2*j+1-k,k) for j in range(k)]
        assert centres[-1]+F(1,16)<=1 and centres[1]-centres[0]>=F(1,8)
        for m in range(n):
            assert sum((-1)**j*comb(n,j)*centres[j]**m for j in range(n+1))==0
        assert 4*k*4*(64+4)<2**16
        q=F(2*a,3*(2*n+1))
        root=F(isqrt(q.numerator*10**24//q.denominator)+1,10**12)
        loss=(1-2*N*root*a**n/(factorial(n)*2**(n-1)))/2
        if loss>best:
            best=loss
            order=n
    print(a,order if best else None,int(best*10**6))
