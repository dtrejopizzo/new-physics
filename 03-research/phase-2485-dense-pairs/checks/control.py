from itertools import combinations,product
from fractions import Fraction as F
m=4
edges=list(combinations(range(m),2))
D=len(edges)
def gram(s):
    w=[[0]*m for _ in range(m)]
    for (i,j),a in zip(edges,s):
        w[i][j],w[j][i]=a,-a
    return [[sum(x*y for x,y in zip(a,b)) for b in w] for a in w]
signs=list(product((-1,1),repeat=D))
for s in signs:
    base=gram(s)
    for P in combinations(range(m),2):
        cost=0
        for j in range(D):
            g=gram(s[:j]+(-s[j],)+s[j+1:])
            cost+=sum((g[a][b]-base[a][b])**2 for a in P for b in P)
        assert cost==16*(m-2)
    for r in signs:
        h=sum(x!=y for x,y in zip(s,r))
        h=min(h,D-h)
        wrong=sum(s[i]*s[j]!=r[i]*r[j] for i,j in combinations(range(D),2))
        assert wrong==h*(D-h)
        assert F(wrong,D*(D-1)//2)<=F(4*h,D)
for m in range(9,101):
    k=4
    assert k*(k-1)//2+k*(m-k)+(m-k)*(m-k-1)//2==m*(m-1)//2
print('384 compressed changes, 4096 orbit comparisons, 92 sector counts passed')
