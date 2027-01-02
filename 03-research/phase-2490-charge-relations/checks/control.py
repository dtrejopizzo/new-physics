from itertools import combinations_with_replacement as combos
from collections import defaultdict
def sums(a):
    s={0}
    for x in a:
        s|={v+x for v in s}
    return s
for q in range(2,7):
    groups=defaultdict(list)
    for n in range(1,q+1):
        for a in combos(range(1,q+1),n):
            groups[sum(a)].append((n,sums(a)))
    pairs=[]
    for s,g in groups.items():
        for m,u in g:
            for n,v in g:
                if u&v=={0,s}:
                    assert s>=m*n
                    pairs.append((m+n,2*q*(m+n)-2*s))
    assert (2*q-1,2*q*q) in pairs
    assert all(r<=2*q-1 and k<=2*q*q for r,k in pairs)
    print(q,len(pairs),max(pairs))
