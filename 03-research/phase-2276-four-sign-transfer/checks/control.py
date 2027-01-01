from itertools import product
from math import factorial, prod
from fractions import Fraction as Q
signs=list(product((-1,1), repeat=4))
for n in range(3):
    for idx in product(range(4),repeat=n):
        assert sum(prod(s)*prod(s[j] for j in idx) for s in signs)==0
assert sum(prod(s)*(1+prod(s)*Q(1,4)) for s in signs)/16==Q(1,4)
for j in (1,2,4,8,16):
    h=[[(-1)**bin(r&k).count('1') for k in range(j)] for r in range(j)]
    assert all(sum(x*y for x,y in zip(h[r],h[k]))==j*(r==k)
               for r in range(j) for k in range(j))
assert 2*Q(1,10)**2/(20000*Q(2,10000)**2)==25
assert sum(Q(25**k,factorial(k)) for k in range(60))>70000000000
print('degree <= 2 null, exchange contrast 1/4, Walsh orders 1..16 dyadic, each tail < 1/70000000000')
