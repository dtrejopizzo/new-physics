from itertools import combinations,permutations
from fractions import Fraction as F
from math import comb
def prob(x,y):
    a,b=0,0
    for p in permutations(x):
        j=sum(u*v for u,v in zip(y,p))%6
        s=(-1)**sum(u>v for i,u in enumerate(p) for v in p[i+1:])
        u,v=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)][j]
        a+=s*u
        b+=s*v
    return F(a*a+a*b+b*b,216)
sets=list(combinations(range(6),3))
def comp(x):
    return tuple(sorted(set(range(6))-set(x)))
P={x:[prob(x,y) for y in sets] for x in sets}
assert all(sum(row)==1 and row==P[comp(x)] for x,row in P.items())
ratios=[2*sum(p*p for p in P[x]) for x in sets if 0 in x]
print(ratios,sum(ratios)/10)
from collections import Counter
assert Counter(ratios)=={F(1,9):6,F(5,36):3,F(1,4):1}
assert sum(ratios)/10==F(2,15)
labels={}
for x in sets:
    b=tuple((0 in x)^(j in x) for j in range(1,5))
    labels.setdefault(b,set()).add(x)
assert len(labels)==10 and all(len(v)==2 and comp(next(iter(v))) in v for v in labels.values())
assert F(69999,70000)**3>F(99995,100000)
print('ten complementary syndromes verified; pure-loss fraction > .99995')
assert F(866,1000)**2<F(3,4)
assert 2*F(69999,70000)**6*(1+F(866,1000))>F(373,100)
print('thermal design ratio > 3.73 at r=1/2')
