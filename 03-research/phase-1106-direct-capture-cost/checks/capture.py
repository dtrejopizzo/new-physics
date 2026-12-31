from fractions import Fraction as F
from itertools import product
from math import isqrt
rays=[v for v in product((-1,1),repeat=3) if v[0]*v[1]*v[2]==1]
for v,w in product(rays,repeat=2):
    assert F(sum(a*b for a,b in zip(v,w))**2,9)==(1 if v==w else F(1,9))
for i,j in product(range(3),repeat=2):
    assert sum(v[i]*v[j] for v in rays)==4*(i==j)
for a in (2,4,8,16,32,64,128):
    N=a**4
    k=isqrt(N)
    m=(N+k+1)//2
    assert 2*m+1-k>=N
    assert F(a,a+1)**k<=F(1,2)**a
    print(N,'modes, endpoint constraints',k,'aperture',F(2*m*(a+1),a))
