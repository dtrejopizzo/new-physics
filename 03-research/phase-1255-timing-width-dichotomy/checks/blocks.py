from fractions import Fraction as F
from itertools import product
from math import comb
count=0
for sizes in product(range(4), repeat=3):
    n=sum(sizes)
    for j in range(n):
        nxt={}
        avg=[F(0)]*3
        for x in product(*(range(s+1) for s in sizes)):
            if sum(x)!=j:continue
            w=F(1,comb(n,j))
            for s,k in zip(sizes,x):w*=comb(s,k)
            for i,s in enumerate(sizes):
                prob=F(s-x[i],n-j)
                avg[i]+=w*prob
                if prob:
                    y=list(x)
                    y[i]+=1
                    y=tuple(y)
                    nxt[y]=nxt.get(y,0)+w*prob
        assert avg==[F(s,n) for s in sizes]
        assert sum(nxt.values())==1
        for y,v in nxt.items():
            w=F(1,comb(n,j+1))
            for s,k in zip(sizes,y):w*=comb(s,k)
            assert w==v
        count+=1
print('Adjacent conditional transitions verified:',count)
