"""Bit 4*i+j marks an observed pair. Order 0+,0-,1+,1-."""
from collections import Counter

def weight(i,j):
    x,y=i//2,j//2
    return (-1)**(i+j+x+y+x*y)

def classify(mask):
    graph=[[] for _ in range(8)]
    edges=0
    for i in range(4):
        for j in range(4):
            if mask & (1<<(4*i+j)):
                continue
            edges+=1
            w=weight(i,j)
            graph[i].append((4+j,w))
            graph[4+j].append((i,-w))
    potential={}
    components=0
    hit=True
    for v in range(8):
        if v in potential:
            continue
        components+=1
        potential[v]=0
        todo=[v]
        while todo:
            a=todo.pop()
            for b,w in graph[a]:
                p=potential[a]-w
                if b not in potential:
                    potential[b]=p
                    todo.append(b)
                elif potential[b]!=p:
                    hit=False
    full=edges==8-components
    assert not full or hit
    return full,hit

counts=[Counter(),Counter()]
first=[{},{}]
for mask in range(65536):
    n=bin(mask).count('1')
    for k,ok in enumerate(classify(mask)):
        if ok:
            counts[k][n]+=1
            first[k].setdefault(n,hex(mask))
for k in range(2):
    print('full' if k==0 else 'hit',sorted(counts[k].items()),first[k][min(counts[k])])
assert counts[0][9]==4096
from itertools import product
weights={(0,2):1,(0,3):-1,(1,0):-1,(1,1):1,(2,0):2,(2,2):-2}
assert sum(1<<(4*i+j) for i,j in weights)==0x53c
def row(i):
    return (1,(-1)**i if i<2 else 0,(-1)**i if i>=2 else 0)
for a,b in product(range(3),repeat=2):
    val=sum(w*row(i)[a]*row(j)[b] for (i,j),w in weights.items())
    assert val==(2*(-1)**((a-1)*(b-1)) if a*b else 0)
local=max(sum(w*u[i]*u[4+j] for (i,j),w in weights.items())
          for u in product((-1,1),repeat=8))
assert local==8
print('six-context contrast local maximum',local,'/ 8')
minimal=[m for m in range(65536) if bin(m).count('1')==6 and classify(m)[1]]
assert len(minimal)==16 and all(classify(65535-m)[0] for m in minimal)
print('all 16 minimal observed graphs are forests')
