from itertools import combinations
from collections import Counter
from math import comb

def wedge(a,b):
    out=Counter()
    for x,v in a.items():
        for y,w in b.items():
            if set(x).isdisjoint(y):
                out[tuple(sorted(x+y))]+=v*w*(-1)**sum(i>j for i in x for j in y)
    return out

def evaluate(d,n,seed):
    r=d-n+2
    # Reference rows and four output rows
    rows=[{(j,):((i+2)**(j+1)+seed*(i+1)+3*j)%17-8 for j in range(r)} for i in range(d+4)]
    if seed==0: rows[0]=rows[1]
    def minor(seq):
        p={():1}
        for i in seq: p=wedge(p,rows[i])
        return p[tuple(range(r))]
    def amp(v,o):
        return sum(c*(-1)**sum(i>j for i in X for j in range(d) if j not in X)*minor([i for i in range(d) if i not in X]+[d+i for i in o]) for X,c in v.items())
    x={X:(sum((i+seed)**2 for i in X)%11)-5 for X in combinations(range(d),n)}
    def F(v):
        return {o:amp(v,o) for o in combinations(range(4),2)}
    y={X:(sum((i+2*seed)**3 for i in X)%13)-6 for X in combinations(range(d),n)}
    lhs=wedge(F(x),F(y))[tuple(range(4))]
    rhs=0
    for ij in combinations(range(d),2):
        down={tuple(i for i in X if i not in ij):v*(-1)**(X.index(ij[0])+X.index(ij[1])-1) for X,v in x.items() if set(ij)<=set(X)}
        rhs+=amp(down,[])*amp(wedge({ij:1},y),range(4))
    assert lhs==rhs
    return lhs!=0

for d,n in [(4,2),(6,3),(7,4),(8,6),(7,6)]:
    print(d,n,sum(evaluate(d,n,s) for s in range(4)))
low=Counter()
for i in range(2):
    for j in range(2):
        X=tuple(range(4*i,4*i+4))+(8+2*j,9+2*j)
        for T in combinations(X,4): low[T]+=1
assert sum(low.values())==60 and max(low.values())==2
assert all(m==1 or max(T)<8 for T,m in low.items())
print("60 removals",len(low),"distinct")
from fractions import Fraction as F
eta=F(1,100)
bound=F(20,3)*eta**8/(1-eta)**2/F(3,10)**2
assert bound<F(8,10**15)
print("two-rail upper at 1 percent, delta .30",bound)
