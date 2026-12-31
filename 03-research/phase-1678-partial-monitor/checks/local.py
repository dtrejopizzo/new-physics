from fractions import Fraction as F
from itertools import product
r=range(4)
# sqrt(2) W in memory-major order
W=((1,-1,0,0),(1,1,0,0),(0,0,1,-1),(0,0,-1,-1))
for d in map(F,['0','1/10','1/2','1']):
    a=1-d
    for i,j in product(range(2),repeat=2):
        O=[[F((u//2,v//2)==(i,j) and u%2==v%2) for v in r] for u in r]
        T=O
        for k in range(4):
            if k%2==0:
                T=[[T[u^2][v^2] for v in r] for u in r]
            T=[[sum(W[x][u]*T[x][y]*W[y][v]*(a if (x^y)&1 else 1) for x,y in product(r,repeat=2))/2 for v in r] for u in r]
        assert all(T[u][v]==O[u][v]*(1 if i==j else a*a) for u,v in product(r,repeat=2))
    print(d,a*a,(1+a*a)/2)
