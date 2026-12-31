from fractions import Fraction as F
from itertools import combinations
from collections import Counter

for L in (2,4,16,128):
    for t in (L,2*L+1):
        for u,v in ((1,0),(0,1)):
            gain=sum((t-F(2*j+1,2))*(F(u,L)+(1 if j<L//2 else -1)*F(4*v,L*L)) for j in range(L))
            assert gain==u*(t-L//2)+v
for n,L in ((12,2),(14,4),(16,2)):
    counts=Counter()
    for m in range(4,n+1,2):
        for row in combinations(range(n),m):
            for pos in combinations(row,m//2):
                if 2*sum(pos)!=sum(row):
                    continue
                sign={x:1 if x in pos else -1 for x in row}
                pieces={}
                for x in row:
                    pieces.setdefault(x//L,[]).append(x)
                runs=[]
                for b in pieces:
                    if b-1 not in pieces:
                        runs.append([])
                    runs[-1].extend(pieces[b])
                if any(sum(sign[x] for x in r) or sum(sign[x]*x for x in r) for r in runs):
                    continue
                counts[m,len(runs)]+=1
                for r in runs:
                    assert len(r)>=4
                    x,y=(next(i for i in r[1:] if sign[i]==s) for s in (1,-1))
                    rest=[i for i in r if i not in (x,y)]
                    d=-sum(sign[i]*i for i in rest)
                    assert d==x-y!=0
                    q=sum(sign[i]*i*i for i in r)
                    assert q==sum(sign[i]*i*i for i in rest)+2*d*y+d*d
                    assert q%2==0
    print(n,L,sorted(counts.items()))
