from fractions import Fraction as F
from itertools import product
b=F(213,1000)
v=F(3,64)
assert (1-b/(1-b))/64>F(11,1000)
assert F(16,10**9)*(64+64**2)<F(1,1000)
assert F(1,4)-F(1,32)==F(7,32)
assert v/(F(1,4)-F(1,64))==F(1,5)
for i,j in product(range(2),repeat=2):
    allowed=[s for s in product(range(2),repeat=4) if not s[i] and not s[2+j]]
    assert len(allowed)==4
    assert [s for s in allowed if 1+sum(s[:2])==1+sum(s[2:])==1]==[(0,0,0,0)]
print('four creation pairs, vacuum support, exchange and slope margins OK')
for p in (0,1):
    states=[s for s in product(range(2),repeat=4) if sum(s)%2==p]
    for j in range(4):
        assert len({s[:j]+s[j+1:] for s in states})==8
    assert sum(not any(s[:2]) for s in states)==2
    assert sum(not any(s) for s in states)==1-p
print('matched three-mode marginals and parity vacancies OK')
