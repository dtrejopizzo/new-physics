from itertools import combinations,product
from fractions import Fraction as F
from math import comb
from collections import Counter
w=F(1,6)
def p0(t):
    return w*(1+2*(1-t)**2+3*(1-t)**4)
for n in (4,5):
    load=Counter()
    rails=set(range(8))
    for s in (rails if n==5 else {None}):
        m=8-(s is not None)
        for T in combinations(sorted(rails-{s}),3):
            for a in product(range(5),repeat=3):
                if sum(a)!=4: continue
                prob=F(1)
                rem=4
                for k in a:
                    prob*=F(comb(rem,k),comb(4,k))
                    rem-=k
                key=[0]*8
                if s!=None: key[s]=1
                for r,k in zip(T,a): key[r]=k
                load[tuple(key)]+=w**(n-2)*prob/(m-2)
    ratios={tuple(sorted(key,reverse=True)):v/w**sum(bool(x) for x in key) for key,v in load.items()}
    for key,v in load.items():
        q=sum(bool(x) for x in key)
        ratio=v/w**q
        assert ratio==ratios[tuple(sorted(key,reverse=True))]
        assert ratio<(1-F(1,100))**(4*q-n)*p0(F(1,100))**(8-q)
    print(n,len(load),max(ratios.values()))
for n in (4,5):
    M=8-n+4
    assert all(sum(set(pair)<=set(t) for t in combinations(range(M),3))==M-2 for pair in combinations(range(M),2))
counts=Counter({0:F(1)})
for _ in range(8):
    nxt=Counter()
    for k,v in counts.items():
        for l,b in [(0,w),(2,2*w),(4,3*w)]: nxt[k+l]+=v*b
    counts=nxt
c=sum(v*comb(k,6) for k,v in counts.items())
assert sum(counts.values())==1
print("tail coefficient",c)
