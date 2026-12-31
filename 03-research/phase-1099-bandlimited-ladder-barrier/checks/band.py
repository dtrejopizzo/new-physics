from fractions import Fraction as Q
from math import comb
C=[1]
for r in range(1,65):
    C.append(sum(C[j]*C[r-1-j] for j in range(r)))
    assert C[r]==comb(2*r,r)//(r+1)<=4**r
for n in (64,128,256,512):
    m=n//8
    u=Q(24,2*n+1)
    assert u<=Q(1,2) and 2*m<=2*n+1
    tail=sum((l-1)*u**l for l in range(m,2*m+1))
    assert tail<=4*(m+1)*u**m
    print(n,m,u,n+m)
