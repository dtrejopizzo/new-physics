from fractions import Fraction as F
from math import comb
bridges=deletions=0
for n in range(2,32):
    for m in range(1,n):
        alpha=F(m,n)
        c=1-alpha
        v=alpha*c/4
        for i in range(m+1):
            t=F(i,n)
            r=c/(1-t)
            assert (1-r)*(1-t)==alpha-t
            assert r*r*(alpha-t)+(1-r)**2*c==c*(1-r)
            a=F(i+1,n+1)
            assert a*a*v+(1-a*a)*v==v
            bridges+=1
        for j in range(1,n+1):
            def mass(k):
                return comb(m,k)*comb(n-m,j-k) if 0<=k<=m and 0<=j-k<=n-m else 0
            assert sum(mass(k)*(m*j-n*k) for k in range(m+1))==0
            deletions+=1
print(bridges,"bridge and smoothing cases,",deletions,"deletion means")
