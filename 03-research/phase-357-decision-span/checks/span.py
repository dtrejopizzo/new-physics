from itertools import product
signs=(-1,1)
edges=[]
for x,y in product(range(2),repeat=2):
    for s,t in product(signs,repeat=2):
        H=(-1)**(x*y)*s*t
        d=(-1)**y if x==0 else -H
        w=1+H*(-1)**y if x==0 else 1
        if w: edges.append((2*x+(s>0),2*y+(t>0),H,d,w))
def score(u):
    def f(i,j,H,d,w):
        if u[i]*u[j+4]!=H:return 0
        return w*(18 if u[i]==d else 11)
    return [f(*e) for e in edges]
tab={u:score(u) for u in product(signs,repeat=8)}
assert max(map(sum,tab.values()))==174
N=len(edges)
assert N==12 and len(tab)==256
conflicts=[(i,j) for i in range(N) for j in range(i)
           if all(row[i]!=18*edges[i][-1] or row[j]!=18*edges[j][-1]
                  for row in tab.values())]
seen={0}
for _ in range(N):
    for i,j in conflicts:
        if i in seen or j in seen:
            seen.update((i,j))
assert len(seen)==N
def subsets(row):
    values=[0]
    for x in row:
        values+=[s+x for s in values]
    return values
best=list(map(max,zip(*(subsets(row) for row in tab.values()))))
gap=min(best[m]+best[-1-m]-best[-1] for m in range(1,2**N-1))
assert gap==14
print('vertices',N,'edges',len(conflicts),'connected',len(seen))
print('full score',best[-1],'least split advantage',gap)
