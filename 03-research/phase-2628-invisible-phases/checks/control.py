from itertools import combinations,product
from math import prod,comb
from fractions import Fraction as F
for d in [5,7,9,11]:
    s=d-1
    V=range(d)
    y=[v for v in product((-1,1),repeat=d) if prod(v)==1]
    weights=[d-2+sum(v) for v in y]
    assert min(weights)==0 and sum(weights)==len(y)*(d-2)
    for n in range(2,d,2):
        for A in combinations(V,n):
            value=sum(w*prod(v[i] for i in A) for v,w in zip(y,weights))
            assert value==(len(y) if n==s else 0)
    rows=[]
    for j in V:
        for plus in combinations([i for i in V if i!=j],s//2):
            rows.append(tuple(0 if i==j else 1 if i in plus else -1 for i in V))
    S=set(rows)
    for j in range(1,d):
        e=tuple(int(i==j)-int(i==0) for i in V)
        assert any(tuple(a-b for a,b in zip(r,e)) in S for r in S)
    assert len(S)==d*comb(s,s//2)
    assert sum(r[0]*r[1] for r in S)==-comb(s,s//2)
    print('slots',d,'orders',s,'max floor',F(1,d-2),'signed rows',len(S))
# d=5 normalized weak capture metric divided by a^(2s) w^s
s=4
assert F(comb(s,s//2),2**s*(s-1)**2)==F(1,24)
print('five slot anchored complete graph coefficient',F(1,24))
