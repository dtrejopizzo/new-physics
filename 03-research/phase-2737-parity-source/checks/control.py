from fractions import Fraction as F
from itertools import product,combinations
words=list(product(range(2),repeat=4))
for s in (F(1,2),F(-1,2)):
    p={x:F(1,8)*(1+s*(-1)**sum(x))/2 for x in words}
    assert sum(p.values())==1 and len(set(p.values()))==2
    for k in range(1,4):
        for ids in combinations(range(4),k):
            for bits in product(range(2),repeat=k):
                assert sum(v for x,v in p.items() if tuple(x[i] for i in ids)==bits)==F(1,2**k)
    assert sum(v*(-1)**sum(x) for x,v in p.items())==s
    # excess area pi on the first control
    assert sum(v*(-1)**sum(x) for x,v in p.items())==sum(F(1,16)*(1+s*(-1)**sum(x[1:]))*(-1)**sum(x[1:]) for x in words)
print('two signs, 16 patterns, all proper coordinate marginals and pi error OK')
