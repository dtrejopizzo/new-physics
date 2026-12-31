from fractions import Fraction as F
from itertools import product
# Exact two-visit CAR rotations. Rows are final writer, early and later outputs.
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def rows(c,s,d,t,sign):
    return [(d*c,d*s,sign*t),(-s,c,0),(-sign*t*c,-sign*t*s,d)]
pairs=[(F(3,5),F(4,5)),(F(5,13),F(12,13)),(F(7,25),F(24,25))]
for (c,s),(d,t) in product(pairs,repeat=2):
    a,b=[rows(c,s,d,t,i) for i in (1,-1)]
    for r in (a,b):
        for i,j in product(range(3),repeat=2):
            assert dot(r[i],r[j])==(i==j)
    assert a[1]==b[1] and a[0][:2]==b[0][:2] and a[0][2]==-b[0][2]
    assert a[2][:2]==tuple(-v for v in b[2][:2])
print('nine signed rotation fixtures passed')
for m in (0,1,7,98):
    r=1
    n=4*r+6*m
    assert n==2*(m+2*r+m+m)
    print('monitors, real constraints, dimensions per lobe',m,n,n+1)
