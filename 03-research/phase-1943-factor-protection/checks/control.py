from fractions import Fraction as Q
from itertools import product
count=0
for i,j,k in product(range(1,16),repeat=3):
    c=Q(i,16)
    t=Q(j,16)**2
    h=Q(k,16)
    outside=c*(1-t)
    pieces=[outside*h,outside*(1-h)]
    weights=[x/(1-t) for x in pieces]
    assert sum(weights)==c
    assert all(x+w*t==w for x,w in zip(pieces,weights))
    assert c-outside==c*t
    count+=1
for i in range(1,1000):
    e=Q(i,1000)
    assert e/2<min(1,2*e)/2<=e
# Balanced extraction on a diagonal signed functional with off-diagonal
# positive dominator. Test both signs using unnormalized vectors (1,2).
for s in (-1,1):
    assert 4-1*(2*s)**2==0
    assert 5+2*(2*s)**2+2*2*s>0
assert (5+8+4+5+8-4)>=8
print(count,'tail reservations; 999 central obstructions; two extraction signs')
