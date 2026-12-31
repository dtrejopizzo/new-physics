from fractions import Fraction as F
from itertools import combinations
def audit(x):
    assert all(sum(row)==0 for row in x)
    sq=lambda z: int(z.real)**2+int(z.imag)**2
    norm=sum(sq(x[j][k]) for j,k in combinations(range(5),2))
    total=0
    for j,k in combinations(range(5),2):
        for l in range(5):
            a,b=sq(x[k][l]-x[j][l]),sq(x[j][k])
            assert a>=b
            total+=min(a,b)
    print('Norm squared before normalization',norm,'FI',F(total,10*norm))
    assert total==5*norm
c=[0,1,1j,-1j,-1]
audit([[c[(k-j)%5] for k in range(5)] for j in range(5)])
g=[0,0,1,1,2]
w=[[0,1,-2],[-1,0,2],[2,-2,0]]
audit([[w[j][k] for k in g] for j in g])
