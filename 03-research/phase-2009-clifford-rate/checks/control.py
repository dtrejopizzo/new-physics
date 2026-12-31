from fractions import Fraction as Q
from math import ceil
for a in (8,16,32,64):
    eps=Q(1,a**3)
    t=Q(4,a)
    for m in (2,10,100,1000,None):
        c=Q(1,m) if m else 0
        K=(1+c)/(c+2*eps-eps**2)
        b=ceil((K-1)/2)
        k=2*b+1
        assert (1+c)*(1-Q(1,k))>=(1-eps)**2
        assert (1+c)*(1-Q(1,k-2))<(1-eps)**2
        assert m is None or 2*b<=m
        for j in range(1,65):
            h=j*j
            if m and h>m+1:
                break
            lam=min(1,t*j/2)
            if (2*lam-lam**2)*((1+c)/h-c)<=2*eps-eps**2:
                assert h>=(1-Q(1,2*a))*K
        print(a,m,b)
