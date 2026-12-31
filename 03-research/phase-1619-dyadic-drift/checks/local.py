from itertools import combinations
from collections import Counter

def inside(i,g):
    size=1
    while 2*size<=g:
        size*=2
    while True:
        j=((i+size-1)//size)*size
        if j+size<=i+g:
            assert size*4>=g
            return j,size
        size//=2

for i in range(128):
    for g in range(1,129):
        j,d=inside(i,g)
        assert i<=j and j+d<=i+g and j%d==0
print("gap tests",128**2)
n,b=16,2
counts=Counter()
for m in range(4,n+1,2):
    for row in combinations(range(n),m):
        for pos in combinations(row,m//2):
            if 2*sum(pos)!=sum(row):
                continue
            sign={x:1 if x in pos else -1 for x in row}
            runs=[]
            for x in row:
                if not runs or x//b>runs[-1][-1]//b+1:
                    runs.append([])
                runs[-1].append(x)
            if any(sum(sign[x] for x in r) for r in runs):
                continue
            gaps=[v[0]//b-u[-1]//b-1 for u,v in zip(runs,runs[1:])]
            if any(g>2*b for g in gaps):
                continue
            suffix=[sum(sign[x]*x for x in row if x>=r[0]) for r in runs]+[0]
            start=row[0]
            used=set()
            for i,r in enumerate(runs):
                assert start==r[0]
                offsets=[x-start for x in r]
                last=sign[r[-1]]*(suffix[i]-suffix[i+1]-sum(sign[x]*(x-start) for x in r[:-1]))
                assert last==offsets[-1]
                if i<len(gaps):
                    g=gaps[i]
                    j,d=inside(r[-1]//b+1,g)
                    assert not used.intersection(range(j,j+d))
                    used.update(range(j,j+d))
                    assert sum(sign[x]*(2*x-b*(2*j+d)) for x in row if x>=b*(j+d))==2*suffix[i+1]
                    start=((start+last)//b+1+g)*b+runs[i+1][0]%b
            counts[m,len(runs),suffix[1:-1].count(0)]+=1
print(sorted(counts.items()))
