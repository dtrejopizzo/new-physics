from fractions import Fraction as Q
from itertools import product
for a in ((Q(1),Q(1,2)),(Q(1),Q(1)),(Q(1),Q(2,3),Q(1,3))):
    m=len(a)
    H=sum(1/v for v in a)
    J=sum(1/v**2 for v in a)
    for x in ([v/H for v in a],[1/J]*m):
        assert sum(y/v**2 for y,v in zip(x,a))==1
        C=sum(1/y for y in x)
        assert C in (H**2,m*J)
        signs=list(product((-1,1),repeat=m))
        for i in range(m):
            for j in range(m):
                assert sum(u[i]*u[j] for u in signs)==len(signs)*(i==j)
        assert all(sum(Q(u[i]**2,1)/x[i] for i in range(m))==C for u in signs)
        print(m,H,J,min(x),C)
# Intermediate threshold with one clamped axis.
x=(Q(7,25),Q(9,50))
assert x[0]+4*x[1]==1 and x[0]/2<x[1]<x[0]
assert 9<sum(1/u for u in x)<10
