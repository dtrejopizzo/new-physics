from itertools import permutations,product
from fractions import Fraction as F
count=0
for r in range(1,9):
    for p in permutations(range(r)):
        follow={a:b-1 for a,b in zip(p,p[1:]) if a<r-1 and b>0}
        cycles=0
        while follow:
            start=next(iter(follow))
            v=start
            while v in follow:
                v=follow.pop(v)
            cycles+=int(v==start)
        assert (cycles==r-1)==(p==tuple(range(r)))
        count+=1
for n in range(2,11):
    sums=[sum(v) for v in product((-1,1),repeat=n)]
    assert sum(F(t*t,n*n) for t in sums)/len(sums)==F(1,n)
    assert sum(t*t-n for t in sums)==0
print(count,'permutations and nine exact sign laws passed')
