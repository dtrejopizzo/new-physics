from fractions import Fraction as F
from itertools import combinations
# one-particle rotation times sqrt(2), order 7 up/down, 8 up/down
r=[[1,0,-1,0],[0,1,0,-1],[1,0,1,0],[0,1,0,1]]
pairs=list(combinations(range(4),2))
b=[[F(r[i][a]*r[j][c]-r[i][c]*r[j][a],2) for a,c in pairs] for i,j in pairs]
def transpose(m):
    return list(map(list,zip(*m)))
def apply(m,v):
    return [sum(x*y for x,y in zip(row,v)) for row in m]
for i in range(6):
    v=[int(j==i) for j in range(6)]
    assert apply(transpose(b),apply(b,v))==v
for i,j in pairs:
    if i>=2 or j<2: continue
    v=[int(t==(i,j)) for t in pairs]
    w=apply(b,v)
    parity=[(-1)**((a<2)+(c<2))*x for (a,c),x in zip(pairs,w)]
    assert apply(transpose(b),parity)==[-int(t==(j-2,i+2)) for t in pairs]
assert 16*F(5,10**8)<F(1,10**6)
assert 58*22<1300
print('six exterior basis columns orthonormal; four code columns give negative swap')
print('pulse count',58*10,'round norm charge ppb',800)
