from fractions import Fraction as F
from itertools import combinations,product
def parts(n,b):
    if not n:
        yield ()
    for j in range(1,min(n,b)+1):
        for rest in parts(n-j,j):
            yield (j,)+rest
for r in range(1,8):
    for dims in parts(2*r,2*r):
        labels=[j for j,d in enumerate(dims) for _ in range(d)]
        assert all(labels[i]!=labels[i+r] for i in range(r))==(max(dims)<=r)
words=list(combinations(range(4),2))
def phase(w,s):
    return (-1)**sum(s[i] for i in w if i<3)
for u,v in combinations(words,2):
    assert sum(phase(u,s)*phase(v,s) for s in product(range(2),repeat=3))==0
for u in words:
    orbit={tuple(sorted((i+j)%3 if i<3 else i for i in u)) for j in range(3)}
    assert orbit=={v for v in words if (3 in v)==(3 in u)}
for s in product(range(2),repeat=3):
    assert phase((0,1),s)*phase((2,3),s)==(-1)**sum(s)
P,Q,H=F(56,625),F(87,1250),F(1,25)
C=2*P+4*Q
assert C/H**2==286
for x in (-1,0,1):
    Y=2*(P+Q+H*x)-C
    assert Y+C/3-H/3==2*H*x
print('Partitions r=1..7, all 15 coherences, 6 cyclic orbits, sign recovery and collected score identities OK')
