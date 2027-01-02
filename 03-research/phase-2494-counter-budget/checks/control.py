from fractions import Fraction as F
from math import comb
from itertools import combinations
count=0
for q in range(2,13):
    r=2*q-1
    assert F(17*q,32*r)<=F(17,48)
    for d in range(2,10):
        h=[2*i-d+1 for i in range(d)]
        norm=sum(x*x for x in h)
        a=[[0]*d for _ in range(r)]
        for x,y in combinations(range(r),2):
            for i in range(d):
                for j in range(d):
                    v=(h[i]-h[j])**2
                    a[x][i]+=v
                    a[y][j]+=v
                    count+=1
        for row in a:
            assert row==[(r-1)*(d*x*x+norm) for x in h]
            assert 2*max(row)<=sum(row)
for l in range(6,25,2):
    for s in range(l+1):
        for j in range(l-s+1):
            v=sum((-1)**(l-t)*comb(l-s,t-s)*comb(t-s,j) for t in range(s,l+1))
            assert v==int(j==l-s)
print('Endpoint assignments',count,'and thinning identities OK')
