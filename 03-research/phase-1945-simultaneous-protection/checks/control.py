from fractions import Fraction as Q
from itertools import combinations
rays=[(1,0,-1),(0,1,-1),(0,0,-2)]
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def cross(x,y):
    return tuple(x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3))
assert dot(rays[0],cross(*rays[1:]))==-2
for x,y in combinations(rays,2):
    z=cross(x,y)
    assert dot(z,z)>0 and dot(x,z)==dot(y,z)==0
# f=(1+cos)/2 in the positive Fourier basis. Diagonal sqrt X_j=1−2^(-j).
def form(v):
    return (sum(x*x for x in v)+sum(x*y for x,y in zip(v,v[1:])))*Q(1,2)
n=0
for k in range(1,10):
    for j in range(2,50):
        v=[1-Q(1,2**i) for i in range(j,j+k)]
        target=1-Q(1,2*k)
        assert 0<=target-form(v)/k<=Q(2,2**j)
        n+=1
print('3 pairs; determinant -2;',n,'Fourier shift bounds')
