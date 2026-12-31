from itertools import combinations
from collections import Counter
from math import isqrt

for n in range(8,33):
    for p in range(2,n//2+1):
        rows={(i,i+h,i+k,i+h+k) for h in range(1,isqrt(p)+1)
              for k in range(h+1,p//h+1) for i in range(n-h-k)}
        assert rows=={(a,b,c,d) for a,b,c,d in combinations(range(n),4)
                      if a+d==b+c and (b-a)*(c-a)<=p}
        for a,b,c,d in rows:
            assert a*a+d*d-b*b-c*c==2*(b-a)*(c-a)
        for j,cap in enumerate((4*p*p,12*p,3,1),1):
            assert max(Counter(t for r in rows for t in combinations(r,j)).values())<=cap
for p in (16,100,1000,10000):
    n=100000
    def count(limit):
        return sum(n-h-k for h in range(1,isqrt(p)+1)
                   for k in range(h+1,min(limit,p//h)+1))
    print(n,p,count(p),count(isqrt(p)))
