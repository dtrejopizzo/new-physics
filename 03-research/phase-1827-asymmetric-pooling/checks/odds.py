"""Finite exact regression for the marginal, odds and phase branches."""
from fractions import Fraction as F
from itertools import product
from math import prod

for a in [F(1,5), F(1,3), F(9,10)]:
    for r in [-a,a]:
        p={x:prod((1+r*s*t)/2 for s,t in zip(x,x[1:]))/2
           for x in product([-1,1],repeat=6)}
        assert sum(p.values())==1
        odds=[]
        for j in range(6):
            assert sum(w for x,w in p.items() if x[j]==1)==F(1,2)
            odds.extend(w/p[x[:j]+(-1,)+x[j+1:]] for x,w in p.items() if x[j]==1)
        D=1+max(odds)
        assert D==1+((1+a)/(1-a))**2
        q=[sum(w for x,w in p.items() if x[0]==x[d]==-1) for d in range(1,6)]
        assert q==[(1+r**d)/4 for d in range(1,6)]
        print('r',r,'cost squared',D,'joint vacancies',*(str(v) for v in q))
