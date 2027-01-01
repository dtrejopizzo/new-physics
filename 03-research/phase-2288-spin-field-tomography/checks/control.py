from itertools import product
from fractions import Fraction as F
from math import factorial
signs=[(1,i,j,i*j) for i,j in product((-1,1),repeat=2)]
for a,b,c,d in product(range(4),repeat=4):
    assert sum(r[a]*t[b]*r[c]*t[d] for r,t in product(signs,repeat=2))==16*((a,b)==(c,d))
I=[[1,0],[0,1]]
X=[[0,1],[1,0]]
Y=[[0,-1j],[1j,0]]
Z=[[1,0],[0,-1]]
for a,b,c,d in product(range(2),repeat=4):
    def el(P,Q):
        return P[a][c]*Q[b][d]
    assert el(Y,X)-el(X,Y)==(2*Y[a][c] if a!=b and c!=d else 0)
    assert el(Z,I)-el(I,Z)==(2*Z[a][c] if a!=b and c!=d else 0)
assert max(abs(r[2]*t[1]-r[1]*t[2]-r[3]*t[3]-1) for r,t in product(signs,repeat=2))<=4
assert F(7,4)**2>3 and (1+F(7,4))**2<8
assert sum(F(50000,8192)**i/factorial(i) for i in range(20))>400
print('256 score identities, 32 embedded operator entries and both 50000-attempt tails below 1/400')
