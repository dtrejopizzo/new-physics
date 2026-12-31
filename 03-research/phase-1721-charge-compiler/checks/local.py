from itertools import combinations,product
from collections import defaultdict, Counter
def match(xs):
    if not xs:
        yield ()
        return
    for y in xs[1:]:
        for tail in match(tuple(x for x in xs[1:] if x!=y)):
            yield ((xs[0],y),)+tail
ms=list(match(tuple(range(8))))
def layer(r,m,k):
    p=list(range(8))
    for i,(a,b) in enumerate(m):
        if k>>i&1:p[a],p[b]=b,a
    return tuple(p[x] for x in r)
def orbit(r,m):
    return {tuple(sorted(layer(r,m,k))):k for k in range(16)}
D=defaultdict(list)
for r in combinations(range(8),4):
    D[tuple(sum(i>>b&1 for i in r if i//4==s) for s in range(2) for b in range(2))].append(r)
print(sorted(Counter(map(len,D.values())).items()))
def route(V):
    for a in ms:
        O=orbit(V[0],a)
        for b in ms:
            R=[orbit(r,b) for r in V]
            if all(O.keys()&q.keys() for q in R):
                return a,b,[(q[x],O[x]) for q in R for x in [min(O.keys()&q.keys())]]
for key,V in D.items():
    d=len(V)
    if d==1:continue
    w=next(w for w in product(range(d),repeat=5) if len({sum(w[i] for i in r if i<5)%d for r in V})==d)
    a,b,K=route(V)
    signs=[]
    for r,(k,l) in zip(V,K):
        t=layer(layer(r,b,k),a,l)
        assert tuple(sorted(t))==V[0]
        signs.append((-1)**sum(x>y for x,y in combinations(t,2)))
    print(key,w,b,a,K,signs)
assert Counter(map(len,D.values()))=={1:20,2:10,3:8,6:1}
for j in range(64):
    g=j^(j>>1)
    assert sum((bin(g>>i).count('1')%2)<<i for i in range(6))==j
print('layers',3+3+6+1+7+1,'auxiliary modes',12+6+12)
