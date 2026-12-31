from fractions import Fraction as F
from math import comb
cases=0
for w in range(2,42,2):
    p=[F(comb(w,i),2**w) for i in range(w+1)]
    r=[F(1,w+1)]*(w+1)
    for t in range(2*w+1):
        a=[p[j]*r[t-j] if 0<=t-j<=w else 0 for j in range(min(t,w)+1)]
        b=[r[j]*p[t-j] if 0<=t-j<=w else 0 for j in range(min(t,w)+1)]
        assert sum(a)==sum(b)>0
        for row in (a,b):
            tail=sum(row)
            for x in row[:-1]:
                assert tail>0 and 0<=x/tail<1
                tail-=x
            assert tail==row[-1]>0
            cases+=1
    assert 2*(2*w+1)+2*sum(2*w-j+1 for j in range(1,w+1))==3*w*w+5*w+2
    if w>=4:
        for z in (-3,-2,-1,2,3,F(1,2)):
            f=[z**j+z**(w-j) for j in range(w+1)]
            for i in range(3):
                f=[y-x for x,y in zip(f,f[1:])]
            assert all(x or y for x,y in zip(f,f[1:]))
print(cases,"sector directions, pulse counts and finite differences passed")
