from itertools import permutations
from operator import itemgetter

orders = [itemgetter(*p) for p in permutations(range(4))]
def norm(s):
    cols = [tuple(x-m for x in c) for c in zip(*s) for m in [min(c)]]
    cols.sort(key=sorted)
    return tuple(sorted(zip(*cols)))

def grow(s):
    return {x[:i]+(x[i]+1,)+x[i+1:] for x in s for i in range(4)}

def cut(s):
    u=grow(s)
    best=(999,)
    g={x:grow([x]) for x in u}
    for order in orders:
        v=sorted(u,key=order)
        shadows=[g[x] for x in v]
        lo,hi=max(1,len(v)//2-2),min(len(v)-1,(len(v)+1)//2+2)
        left=set().union(*shadows[:lo-1])
        right=set().union(*shadows[hi:])
        sizes={}
        for i in range(hi,lo-1,-1):
            sizes[i]=len(right)
            right.update(shadows[i-1])
        for i in range(lo,hi+1):
            left.update(shadows[i-1])
            a,b=len(left),sizes[i]
            cost=max(a,b),a+b,max(i,len(v)-i)
            if cost<best:
                best=cost
                pair=v[:i],v[i:]
    return tuple(map(norm,pair))

seen={( (0,0,0,0), )}
todo=seen.copy()
depth=0
while todo:
    print(depth,len(todo),max(map(len,todo)))
    assert len(seen)<10000
    todo={t for s in todo for t in cut(s)}-seen
    seen.update(todo)
    depth+=1
print("closed",len(seen),"states",max(map(len,seen)),"width",max(max(map(max,s)) for s in seen))

def options(s):
    u=grow(s)
    for order in orders:
        v=sorted(u,key=order)
        for i in range(max(1,len(v)-23),min(len(v),24)):
            l=norm(v[:i])
            if l in seen:
                r=norm(v[i:])
                if r in seen:
                    yield l,r

graph={s:set(options(s)) for s in seen}
for cap in range(23,15,-1):
    pool={s for s in seen if len(s)<=cap}
    while True:
        viable={s for s in pool if any(l in pool and r in pool for l,r in graph[s])}
        if viable==pool:break
        pool=viable
    print(cap,len(pool),((0,0,0,0),) in pool)
