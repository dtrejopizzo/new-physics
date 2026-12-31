"""Counts for a universal axis mixture, with exact binary retrieval identities."""
from itertools import product
from fractions import Fraction as F
signs=(-1,1)
axes=[a for a in product(signs,repeat=4)
      if sum((-1)**(x*y)*a[x]*a[2+y] for x,y in product(range(2),repeat=2))==2]
assert len(axes)==8
for x,y,s,t in product(range(2),range(2),signs,signs):
    H=(-1)**(x*y)*s*t
    words=[(s*a[x],t*a[2+y]) for a in axes]
    for u,v in product(signs,repeat=2):
        assert words.count((u,v))==(3 if u*v==H else 1)
    for d in signs:
        for u,v in product(signs,repeat=2):
            win=int(u*v==H)
            for reply in signs:
                score=F(reply*d*(u+H*v),2)
                assert score<=win
                if reply==(1 if u==d and v==H*d else -1):
                    assert score==win
print('8 axis tables, every signed pair has word multiplicities 3,3,1,1')
print('both targets and all replies checked')
for h in [F(3,8),F(21,50),F(1)]:
    for p,r in [(F(3,8),h),(F(3,4),min(2*h,1))]:
        a,b=r/p,(1-r)/(1-p)
        assert p*a+(1-p)*b==1
        assert (p*abs(a-1)+(1-p)*abs(b-1))/2==r-p
print('tilt normalization and TV spot checks passed')
