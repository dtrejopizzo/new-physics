from fractions import Fraction as F
from itertools import combinations
# Columns A0,A1,B0,B1, rows 0+,0-,1+,1-, scale sqrt(2)
M=((1,0,1,0),(1,0,-1,0),(0,1,0,1),(0,1,0,-1))
cols=[]
for i,j in ((0,2),(0,3),(1,2),(1,3)):
    cols.append([F(M[a][i]*M[b][j]-M[a][j]*M[b][i],2) for a,b in combinations(range(4),2)])
for i,c in enumerate(cols):
    for j,d in enumerate(cols):
        assert sum(x*y for x,y in zip(c,d))==(i==j)
for k,(a,b) in enumerate(combinations(range(4),2)):
    if a<2<=b:
        assert 2*cols[1][k]==(-1)**b and 2*cols[2][k]==-(-1)**a
v=F(9,10)
for p in (F(1,2),F(1,4)):
    t=p*v*v
    sep=4*t*t
    assert sep/p<2*v*v
    print('odd mass',p,'separable',sep,'joint',sep/p,'ratio',1/p)
