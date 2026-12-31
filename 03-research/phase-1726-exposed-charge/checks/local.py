from itertools import combinations,permutations
from math import comb
def det(rows):
    total=0
    for p in permutations(range(len(rows))):
        s=(-1)**sum(i>j for i,j in combinations(p,2))
        for i,j in enumerate(p):s*=rows[i][j]
        total+=s
    return total
for R,m,k in [(4,2,1),(8,4,2),(12,3,3)]:
    rows=[tuple((i+1)**j for j in range(m)) for i in range(R)]
    sets=list(combinations(range(R),m))
    def minor(r):return det([rows[i] for i in r])
    def charge(r):
        return tuple((len(t),sum(i//2 for i in t),sum(i%2 for i in t)) for s in range(R//4) for t in [[i%4 for i in r if i//4==s]])
    tests=0
    for a,b in combinations(sets,2):
        if sum(a)!=sum(b):continue
        i=next(x for x in a if x not in b)
        assert minor(a)*minor(b)==sum(minor([j if x==i else x for x in a])*minor([i if x==j else x for x in b]) for j in b if j not in a)
        tests+=1
    assert all(sum(r)==sum(4*s*u+2*v+w for s,(u,v,w) in enumerate(charge(r))) for r in sets)
    W=m*(R-m)
    L=2*k+2*R+2
    assert comb(R,m)*(m*3**k)**2*4<=2**(2*L)
    print(R,m,'ties',tests,'exponent',2*R+4*W*W*(2*L+1)+k)
