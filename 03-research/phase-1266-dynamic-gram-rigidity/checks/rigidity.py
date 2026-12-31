from math import comb, factorial
from fractions import Fraction as F
def falling(x,k):
    a=1
    for i in range(k):
        a*=x-i
    return a
terms = 0
for m in range(1,13):
    n=5*m+1
    for j in range(n+1):
        row=[]
        for k in range(m+1):
            v=F(falling(j,k)*falling(n-j,m-k),falling(n,m))
            assert v==F(comb(n-m,j-k) if j>=k else 0,comb(n,j))
            row.append(comb(m,k)*v)
            terms+=1
        assert sum(row)==1
        if j<=m:
            assert row[j]>0 and not any(row[j+1:])
        for r in range(1,min(m,j)+1):
            assert F(comb(n,j),comb(n,j-r))==F(falling(n-j+r,r),falling(j,r))
    for r in range(1,m+1):
        assert n-r>2*m+2*r
        assert falling(-1,r)!=0 and falling(0,r)==0
        assert falling(-1,r-1)==(-1)**(r-1)*factorial(r-1)
print(terms,"suffix coefficients, normalization, triangularity and lag controls")
