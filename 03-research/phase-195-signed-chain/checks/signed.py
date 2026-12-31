from fractions import Fraction as F
from itertools import combinations
I=(1,2,3,4)
def step(g,j):
    def move(x):
        a=abs(x)
        if j==4:
            return -x if a<=2 else x
        return (1 if x>0 else -1)*(a+(a==j)-(a==j+1))
    y=tuple(map(move,g))
    return y if y[0]>0 else tuple(-x for x in y)
todo={}
tour=[]
def visit(g):
    edges=todo.setdefault(g,[1,2,3,4])
    while edges:
        j=edges.pop()
        visit(step(g,j))
        tour.append(j)
visit(I)
tour.reverse()
g=I
seen=set()
for j in tour:
    seen.add((g,j))
    g=step(g,j)
assert g==I and len(todo)==96 and len(seen)==len(tour)==384
print('forward, 4 denotes sign gate',''.join(map(str,tour)))
pairs=list(combinations(range(4),2))
def wedge(g,p):
    a,b=(g[i] for i in p)
    s=(1 if a*b>0 else -1)*(1 if abs(a)<abs(b) else -1)
    return tuple(sorted((abs(a)-1,abs(b)-1))),s
for x in pairs:
    for y in pairs:
        out={(a,b):0 for a in pairs for b in pairs}
        for g in todo:
            a,s=wedge(g,x)
            b,t=wedge(g,y)
            out[a,b]+=s*t
        assert all(v==16*(x==y and a==b) for (a,b),v in out.items())
print('36 matrix units verified')
peak=F(22,7)*768/8192
assert peak<F(295,1000) and peak**2<F(87,1000)
