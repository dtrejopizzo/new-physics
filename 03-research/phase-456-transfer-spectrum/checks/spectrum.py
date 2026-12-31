from fractions import Fraction as F
from itertools import product
def det(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def residual(a,b):
    return [[(i==j)-sum(x*y for x,y in zip(a[i],b[j])) for j in range(2)] for i in range(2)]
cases=0
for u,v in product([F(1,4),F(1,2),F(3,4)],repeat=2):
    a=[[u,0],[0,v]]
    for x,y,z in product([F(0),F(1,4),F(1,2)],repeat=3):
        b=[[x,z],[z*v/u,y]]
        # a b* symmetric and positive semidefinite
        h=residual(a,b)
        if u*v*x*y<(z*v)**2: continue
        R=residual(b,b)
        if R[0][0]<=0 or det(R)<=0: continue
        gap=det(h)**2-det(residual(a,a))*det(R)
        assert gap>=0 and (gap==0)==(a==b)
        cases+=1
print('aligned determinant fixtures',cases)
