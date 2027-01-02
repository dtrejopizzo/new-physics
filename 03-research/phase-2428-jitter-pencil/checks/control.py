from fractions import Fraction as F
from itertools import permutations,product,combinations
from math import prod
for v in product((-1,0,1),repeat=6):
    a,b,c,d,e,f=v
    M=[[0]*4 for _ in range(4)]
    for (i,j),x in zip(combinations(range(4),2),v):
        M[i][j],M[j][i]=x,-x
    det=sum((-1)**sum(p[i]>p[j] for i,j in combinations(range(4),2))*prod(M[i][p[i]] for i in range(4)) for p in permutations(range(4)))
    assert det==(a*f-b*e+c*d)**2
epsilon=F(22,140)
assert F(1,2)-epsilon**2-epsilon>F(31,100)
assert [i for i in range(-2,3) if (i-2)%5==0]==[2]
print("729 skew determinants, margin and harmonic selection passed")
