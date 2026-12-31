"""Rational checks of posterior moment eigenvalues and label accuracy."""
from fractions import Fraction as F
for f in (F(0),F(1,100),F(1,2),F(1)):
    G=[[F(0) for _ in range(3)] for _ in range(3)]
    accuracy=F(0)
    for k in range(3):
        pk=f/3+(1-f)*(k==0)
        for yes in (True,False):
            m=1 if yes else 2
            p=pk*m/3
            v=[F(int((i==k)==yes),m) for i in range(3)]
            accuracy+=p*max(v)
            for i in range(3):
                for j in range(3):
                    G[i][j]+=p*v[i]*v[j]
    assert accuracy==F(2,3)
    for axis,value in [([1,1,1],F(1,3)),([0,1,-1],f/6),([2,-1,-1],F(1,3)-f/6)]:
        assert [sum(x*y for x,y in zip(row,axis)) for row in G]==[value*x for x in axis]
    print('random fraction',f,'accuracy',accuracy,'least eigenvalue',f/6)
