from math import comb
from fractions import Fraction as F
count = 0
for n in range(2,41):
    for m in range(1,n):
        a = F(m,n)
        for j in range(n+1):
            p = [F(comb(m,k)*comb(n-m,j-k),comb(n,j))
                 for k in range(max(0,j+m-n),min(j,m)+1)]
            start = max(0,j+m-n)
            assert sum(p)==1
            assert sum(k*v for k,v in enumerate(p,start))==a*j
            assert sum((k-a*j)**2*v for k,v in enumerate(p,start))==a*(1-a)*j*(n-j)/(n-1)
            count += 1
print(count, "prefix weight laws: normalization, conditional mean and variance")
