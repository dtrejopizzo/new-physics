from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import prod
for b in range(1,6):
    roots=[[9+i,3+i,2,1+i,1,2] for i in range(b)]
    counts=(0,4,5,6,7,8)
    r=[F(i+1,101+b) for i in range(b)]
    normal=prod(sum(x*x for x in row) for row in roots)
    group=Counter()
    for v in product(range(6),repeat=b):
        if sum(t>=3 for t in v)!=1: continue
        j=next(i for i,t in enumerate(v) if t>=3)
        m=tuple(counts[t]-2*(i==j) for i,t in enumerate(v))
        group[m]+=r[j]*prod(row[t] for row,t in zip(roots,v))
    T=sum(x*x for x in group.values())/normal
    params=[]
    for row in roots:
        Z=sum(x*x for x in row)
        params.append((F(sum(x*x for x in row[3:]),Z),F(row[1]*row[3]+row[2]*row[4],Z)))
    D=sum(r[i]**2*p*prod(1-u for j,(u,_) in enumerate(params) if i!=j) for i,(p,h) in enumerate(params))
    C=sum(r[i]*r[j]*h*k*prod(1-u for l,(u,_) in enumerate(params) if l not in (i,j)) for i,(_,h) in enumerate(params) for j,(_,k) in enumerate(params) if i!=j)
    assert D+C==T
    V={m:x*x/(T*normal) for m,x in group.items()}
    assert sum(V.values())==1
    assert all(V[m]*T==x*x/normal for m,x in group.items())
    print(b,len(group),"fibres OK")
for k in range(2,21):
    e=F(1,k)
    p=e**6
    h2=e**4*p
    b=k**4
    assert (b-1)*h2/(p*(1-p))==(1-e**4)/(1-e**6)
print("19 sparse ratios OK")
