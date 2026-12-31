from fractions import Fraction as Q
from itertools import combinations
from math import comb
def success(a,b,p):
    return sum(max(p*x,(1-p)*y) for x,y in zip(a,b))
for n,k in ((3,2),(4,2),(6,3),(8,4)):
    sets=list(combinations(range(n),k))
    full=[tuple(Q(i==j,comb(n-1,k-1)) for S in sets for j in S) for i in range(n)]
    full.append((Q(1,len(sets)*k),)*(len(sets)*k))
    out=[tuple(sum(row[j:j+k]) for j in range(0,len(row),k)) for row in full]
    for i,j in combinations(range(n+1),2):
        grid={Q(0),Q(1)}
        for a,b in ((full[i],full[j]),(out[i],out[j])):
            grid.update(y/(x+y) for x,y in zip(a,b) if x+y)
        gaps=[]
        for p in grid:
            gap=success(full[i],full[j],p)-success(out[i],out[j],p)
            target=min(p,1-p)*Q(k-1,n-1) if j<n else max(0,p-(1-p)/n)-max(0,p-(1-p)*k/n)
            assert gap==target
            gaps.append(gap)
        assert max(gaps)==(Q(k-1,2*(n-1)) if j<n else Q(k-1,n+k))
    for i,row in enumerate(full):
        ret=[v/k for v in out[i] for _ in range(k)]
        assert sum(abs(x-y) for x,y in zip(row,ret))/2==(Q(k-1,k) if i<n else 0)
    print(n,k,len(sets),Q(k-1,2*(n-1)),Q(k-1,n+k),Q(k-1,k))
