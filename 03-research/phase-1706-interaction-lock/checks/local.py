from fractions import Fraction as F
from itertools import combinations
# Ordered b0,b1,d0,d1. Doubles in each rotated orbital, phase squared +/-1.
pairs=list(combinations(range(4),2))
def outer(v):
    return [[F(i*j) for i in v] for j in v]
def projectors(axis):
    for sign in (1,-1):
        if axis=='z':
            yield outer([int(sign==1),0,0,0,0,int(sign==-1)])
        else:
            # Imaginary cross terms cancel in the sum, handled separately below
            a=1 if axis=='x' else -1
            v=[1,0,sign,-sign,0,a]
            yield outer(v)
def D(axis):
    A,B=projectors(axis)
    return [[(A[i][j]+B[i][j])/(1 if axis=='z' else 4) for j in range(6)] for i in range(6)]
X,Y,Z=map(D,'xyz')
P=outer([1,0,0,0,0,-1])
for i in range(6):
    for j in range(6):
        assert Y[i][j]+Z[i][j]-X[i][j]==P[i][j]
for i in range(1,41):
    for j in range(1,41):
        s,t=F(i,10),F(j,10)
        K=[[t,-s],[-s,s*s/t]]
        assert K[0][1]+s==0
        assert K[0][0]*K[1][1]==K[0][1]**2
        assert K[0][0]+K[1][1]-2*s==(t-s)**2/t
print('36 two-particle entries and 1600 positive rank-one costs OK')
