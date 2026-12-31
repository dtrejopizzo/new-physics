from itertools import product,permutations
from fractions import Fraction as F
from collections import Counter
signs=(-1,1)
settings=list(product(range(2),signs))
tables=list(product(signs,repeat=4))
counts=Counter()
for a,b in permutations(range(4),2):
    edges=[]
    for i,(x,s) in enumerate(settings):
        for j,(y,t) in enumerate(settings):
            h=(-1)**(x*y)*s*t
            k=2*x+y
            w=1+h*((a==k)-(b==k))
            if w:
                edges.append((i,j,h,w))
    assert sorted(e[3] for e in edges)==[1]*8+[2]*4
    valid=0
    for target in product(signs,repeat=12):
        balance=[0]*8
        for (i,j,h,w),d in zip(edges,target):
            balance[i]+=w*d
            balance[4+j]+=w*d*h
        if any(balance):
            continue
        valid+=1
        best=0
        for u,v in product(tables,repeat=2):
            win=hit=0
            for (i,j,h,w),d in zip(edges,target):
                win+=w*(u[i]*v[j]==h)
                hit+=w*(u[i]==d and v[j]==h*d)
            assert 2*hit==win
            best=max(best,hit)
        assert best==6
    counts[valid]+=1
    print(a,b,valid)
print(sorted(counts.items()))
u=F(8536,10000)
assert 2*(2*u-1)**2>1
r=F(1,100)
d=(1+r*r)*u/2+(1-u)*r
assert d<F(854,2000)+F(146,1000)*r
print('yes upper',d,'expected audit upper',50000*F(14,100)*d)
