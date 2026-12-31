from itertools import product
from fractions import Fraction as F
from math import comb, prod
from collections import defaultdict

ratios = paths = 0
for b,m in [(2,4),(3,4),(4,2)]:
    n = b*m
    for j in range(1,n+1):
        law = defaultdict(F)
        for k in product(range(m+1), repeat=b):
            if sum(k)!=j-1:
                continue
            for i in range(b):
                z = list(k)
                z[i] += 1
                law[tuple(z)] += F(prod(comb(m,x) for x in k),b*comb(n,j-1))
        assert sum(law.values())==1
        for k in product(range(m+1), repeat=b):
            if sum(k)!=j:
                continue
            r = F(n-j+1,j*b)*sum(F(x,m+1-x) for x in k)
            assert law[k]==r*F(prod(comb(m,x) for x in k),comb(n,j))
            ratios += 1
    for k in product(range(m+1), repeat=b):
        for a in product(range(3), repeat=b):
            z = [x+y for x,y in zip(k,a)]
            if max(z[:-1])>m:
                continue
            q = sum(a)
            for i,c in enumerate([m//2]+z[:-1]):
                if i:
                    assert q==sum(a[i-1:])+k[i-1]-m//2
                assert sum((t+1)*c//m-t*c//m for t in range(m))==c
                q += k[i]-c
            assert q+m//2==z[-1]
            paths += 1
print(ratios,"mass ratios,",paths,"delayed schedules")
