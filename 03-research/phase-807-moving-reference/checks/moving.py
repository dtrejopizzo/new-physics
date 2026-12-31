from fractions import Fraction as F
from itertools import product,combinations
from math import comb
T=F(560,4369)
for c in (F(1),F(4,5),F(1,2),F(1,4)):
    print('cosine floor, risk bound',c,min(4,64/(50000*T*T*c*c)))
for m in range(2,9):
    for f in product((-1,0,1),repeat=m):
        if sum(f) or not any(f):
            continue
        j=max(i for i,a in enumerate(f) if a)
        assert j>=1 and abs(sum(f[j:]))==1
    n=2*(m//2)
    visits=[[0]*n for _ in range(n)]
    for s in combinations(range(n),n//2):
        for i in s:
            for j in range(n):
                if j not in s:
                    visits[i][j]+=1
    assert all(visits[i][j]*n*(n-1)==comb(n,n//2)*(n//2)**2 for i in range(n) for j in range(n) if i!=j)
print('balanced allocations and terminal harmonics through length eight OK')
