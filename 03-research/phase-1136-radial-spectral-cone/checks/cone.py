from fractions import Fraction as Q
from itertools import product
vs=[(i,j,i*j) for i,j in product((-1,1),repeat=2)]
for weights in product(range(4),repeat=4):
    g=[[sum(w*v[i]*v[j] for w,v in zip(weights,vs)) for j in range(3)] for i in range(3)]
    recovered=tuple(Q(g[0][0]+sum(v[i]*v[j]*g[i][j] for i in range(3) for j in range(i)),4) for v in vs)
    assert recovered==weights
print('256 cone inversions')
p,q=(3,7,1,5),(5,1,7,3)
for k in range(4):
    a,b=[sum(Q(w,16)*i**k for i,w in enumerate(row,1)) for row in (p,q)]
    assert (a==b)==(k<3)
    print(k,a,b)
