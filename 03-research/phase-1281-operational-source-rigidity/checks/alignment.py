from fractions import Fraction as F
from itertools import product
count=0
for r in product(range(4),repeat=5):
    norm=sum(x*x for x in r)
    if not norm:
        continue
    v=[(F(1-i*i,1+i*i),F(2*i,1+i*i)) for i in range(len(r))]
    a=sum(x*y*sum(b*c for b,c in zip(u,w)) for x,y,u,w in zip(r,r[1:],v,v[1:]))
    rough=sum((x-y)**2 for x,y in zip((0,)+r,r+(0,)))
    diff=sum(x*y*sum((b-c)**2 for b,c in zip(u,w)) for x,y,u,w in zip(r,r[1:],v,v[1:]))
    assert 2*norm-2*a==rough+diff
    for gap in (1,3,10):
        s=r+(0,)*gap+r
        assert sum(x*y for x,y in zip(s,s[1:]))==2*sum(x*y for x,y in zip(r,r[1:]))
    count+=1
print(count,"energy identities and",3*count,"disconnected duplication tests")
