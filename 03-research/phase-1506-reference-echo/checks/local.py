from fractions import Fraction as F
from itertools import combinations
from collections import Counter
I=(1,2,3,4)
A=(2,3,1,-4)
B=(2,4,3,1)
def step(g,h):
    v=tuple(g[abs(x)-1]*(1 if x>0 else -1) for x in h)
    return v if v[0]>0 else tuple(-x for x in v)
todo=[I]
G=set(todo)
while todo:
    h=todo.pop()
    for a in (A,B):
        y=step(a,h)
        if y not in G:
            G.add(y)
            todo.append(y)
assert len(G)==96
edges={g:[A,B] for g in G}
stack=[(I,None)]
tour=[]
while stack:
    g=stack[-1][0]
    if edges[g]:
        a=edges[g].pop()
        stack.append((step(a,g),a))
    else:
        tour.append(stack.pop()[1])
tour=tour[-2::-1]
g=I
seen=set()
for a in tour:
    seen.add((g,a))
    g=step(a,g)
assert len(seen)==len(tour)==192 and g==I
pairs=list(combinations(I,2))
def act(g,s):
    i,j=[g[x-1] for x in s]
    return tuple(sorted((abs(i),abs(j)))),(1 if i*j>0 else -1)*(1 if abs(i)<abs(j) else -1)
for s in pairs:
    for t in pairs:
        C=Counter()
        for g in G:
            i,x=act(g,s)
            j,y=act(g,t)
            C[i,j]+=x*y
        assert all(C[i,j]==16*(s==t and i==j) for i in pairs for j in pairs)
print('96 projective vertices, all 36 matrix units checked')
print('forward',''.join('A' if a==A else 'B' for a in tour))
e=F(1,3*10**3)+F(1,4000)
assert e==F(7,12000)
assert (F('.0025')+e)**2+F('.0025')**2<F('.004')**2
print('one cycle residual ceiling',e)
# Pair-order sign of the projected bonding determinant in signal-first order.
def sign(S):
    return (-1)**sum(i>j for i in S for j in I if j not in S)
def hop(S,i,j):
    assert j in S and i not in S
    return (-1)**sum(min(i,j)<k<max(i,j) for k in S)
for i in I:
    for j in I:
        if i==j:continue
        for S in map(set,pairs):
            if j in S and i not in S:
                T=S-{j}|{i}
                assert sign(S)*sign(T)*hop(S,i,j)==-hop(set(I)-S,j,i)
print('complement hopping signs passed')
