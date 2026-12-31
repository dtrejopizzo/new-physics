from itertools import product,combinations
from fractions import Fraction as Q
rays=[(a,b,a*b) for a,b in product((-1,1),repeat=2)]
for u,v in product(rays,repeat=2):
    assert sum(i*j for i,j in zip(u,v))+1==4*(u==v)
for u,v,w in combinations(rays,3):
    assert abs(sum(u[i]*(v[i-2]*w[i-1]-v[i-1]*w[i-2]) for i in range(3)))==4
for i,j in combinations(range(3),2):
    assert [sum(v[i]*v[j]*v[k] for v in rays) for k in range(3)]==[4*(k not in (i,j)) for k in range(3)]
c=Q(1,8)
for m in (16,256,4096):
    t=Q(1,128*m)
    print(m,8*c*c*t/9,Q(1,4*m*m))
