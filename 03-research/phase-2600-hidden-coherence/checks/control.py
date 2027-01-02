from itertools import combinations,product
from fractions import Fraction as F
edges=list(combinations(range(4),2))
p={e:F(k,21) for k,e in enumerate(edges,1)}
assert sum(p.values())==1
for e in edges:
    a,b=e
    for f in edges:
        i,j=f
        assert sum((-1)**(x[i]+x[j]) for x in product(range(2),repeat=4) if x[a]==x[b])==8*(e==f)
        assert sum((set(f)^set(h))==set(e) for h in edges)<=1
print(sum(v*v for v in p.values()))
for u in [F(1),F(1,2),F(1,4)]:
    for L in range(int(32/u),200):
        b=int(u*L/8)
        assert u-(1+u)*F(2*b,L)>=u/2
assert F(4096,16)==256
print('window checks passed',256,4096)
