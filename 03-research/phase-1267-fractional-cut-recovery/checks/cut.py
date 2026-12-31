from fractions import Fraction as F
from math import comb
count = 0
for n in range(3,36):
    for m in range(1,n):
        c=F(n-m,n)
        for k in range(1,m+1):
            for h in range(n-m):
                j=k+h
                a=F(comb(m,k)*comb(n-m,h),comb(n,j))
                assert F(comb(m,k-1)*comb(n-m,h),comb(n,j-1))==a*F(k*(n-j+1),(m-k+1)*j)
                assert F(comb(m,k-1)*comb(n-m,h+1),comb(n,j))==a*F(k*(n-m-h),(m-k+1)*(h+1))
                assert F(k,m)-F(j,n)==c*(F(k,m)-F(h,n-m))
                count+=1
print(count,"admissible ratio pairs and first-order identities")
