from fractions import Fraction as F
from itertools import product,permutations
orders=list(permutations(range(4)))
count=0
for mask in product((0,1),repeat=4):
    k=sum(mask)
    alpha=F(k,4)
    pi=F(k*(k-1),12)
    for i,j in permutations(range(4),2):
        assert F(sum(mask[p[i]] for p in orders),24)==alpha
        assert F(sum(mask[p[i]]*mask[p[j]] for p in orders),24)==pi
    if pi:
        for h in range(1,65):
            q=F(h,64)
            assert (pi/alpha*alpha*q)**2==pi*(pi*q*q)
            count+=1
for h in range(1,200):
    s=F(h,400)
    assert 4*s+1<=max(2*s+2,4*s+F(3,2))
print('192 mask-address checks,',count,'scale identities and 199 exponents passed')
