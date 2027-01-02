from fractions import Fraction as F
from itertools import product,combinations
labels=set(range(16))|{16,32,48}
accepted={(a,b) for a,b in product(labels,repeat=2) if a^b==63}
assert accepted=={(15,48),(48,15)}
edges=list(combinations(range(4),2))
pairs=[(x,y) for x,y in combinations(edges,2) if not set(x)&set(y)]
assert len(pairs)==3 and all(sum(e in m for m in pairs)==1 for e in edges)
assert F(24,399)<F(61,1000)
assert F(6,2500)+F(61,1000)<F(8,100)<F(16,100)-F(61,1000)
z=F(1,16)
p=F(4,6**4)
bound=100000*p*z*z/(3*(1-z))
assert bound<F(44,100)<F(67,100)**2
print('Accepted pairs',sorted(accepted),'matchings',len(pairs))
print('Squared TV upper bound',bound)
