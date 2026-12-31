# Integer exterior algebra. L/i on each support orbital is scaled by two.
from itertools import combinations, product
from collections import defaultdict

def wedge(rows):
    vec={0:1}
    for row in reversed(rows):
        out=defaultdict(int)
        for i,w in row:
            for mask,v in vec.items():
                if not mask>>i&1:
                    sign=(-1)**(bin(mask%(1<<i)).count("1"))
                    out[mask|1<<i]+=sign*w*v
        vec=out
    return vec

def subs():
    return [p for r in range(5) for p in combinations(range(4),r)]
def orbit(i,kind):
    j=3*(i//2)
    if kind=='b':
        return [(j+1,1),(j+2,-1)]
    if not i%2:
        return [(j,1)]
    return [(j+1,1),(j+(2 if kind=='a' else 0),1)]
def state(p,kind):
    return wedge([orbit(i,kind) for i in p])
def dot(x,y):
    return sum(v*y.get(m,0) for m,v in x.items())
def annihilate(p,v):
    for i in p:
        out=defaultdict(int)
        for j,w in orbit(i,'m'):
            for mask,z in v.items():
                if mask>>j&1:
                    out[mask^1<<j]+=w*z*(-1)**(bin(mask%(1<<j)).count("1"))
        v=out
    return v
for signs in [(1,-1),(1,1),(1,-2)]:
    count=0
    for r in range(5):
        basis=[p for p in subs() if len(p)==r]
        for I,J in product(basis,repeat=2):
            weight=sum(signs[i//2] for i in I+J if i%2)
            count+=weight==0
            for K in subs():
                rows=[orbit(i,'a') for i in K]
                x=wedge(rows)
                y=defaultdict(int)
                for t,i in enumerate(K):
                    z=wedge(rows[:t]+[orbit(i,'b')]+rows[t+1:])
                    for m,v in z.items():
                        y[m]+=signs[i//2]*v
                for H in subs():
                    if len(H)!=len(K):
                        continue
                    # evaluate by also generating the tangent of the bra below
                    h=state(H,'a')
                    hy=defaultdict(int)
                    for t,i in enumerate(H):
                        z=wedge([orbit(j,'b' if t==u else 'a') for u,j in enumerate(H)])
                        for m,v in z.items():
                            hy[m]+=signs[i//2]*v
                    left=annihilate(I,h)
                    right=annihilate(J,x)
                    assert dot(left,annihilate(J,y))+dot(annihilate(I,hy),right)==weight*dot(left,right)
    print(signs,count,'of 70')
