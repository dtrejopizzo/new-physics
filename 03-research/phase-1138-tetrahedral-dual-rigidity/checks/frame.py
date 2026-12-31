from fractions import Fraction as Q
from itertools import product
vs=[(i,j,i*j) for i,j in product((-1,1),repeat=2)]
pairs=[(0,1),(0,2),(1,2)]
for i,j in product(range(3),repeat=2):
    assert sum(v[i]*v[j] for v in vs)==4*(i==j)
for v in vs:
    for a,b in product(range(-4,5),repeat=2):
        h=[a,b,-a-b]
        y=[0]*3
        for (i,j),x in zip(pairs,h):
            y[i]+=x*v[i]
            y[j]+=x*v[j]
        assert sum(i*j for i,j in zip(y,v))==0
        assert sum(t*t for t in y)==sum(t*t for t in h)
c=Q(1,8)
r2=4*c*c/3
curv=2-2*(2*c*c/3)/(3*r2/2)
assert curv==Q(4,3)
print('four frame vertices, 324 tangent tests, curvature',curv)
