from fractions import Fraction as F
from itertools import product
grid=[-3,-1,0,1,3]
occ=[F(9,10),F(3,4),F(1),F(1,4),F(1,10)]
count=0
for angles in product([F(-1),F(1,3),F(1,5),F(2)],repeat=5):
    U=[[F(i==j) for j in range(5)] for i in range(5)]
    for (i,j),t in zip([(0,2),(1,3),(2,4),(0,4),(1,2)],angles):
        c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
        a,b=U[i],U[j]
        U[i]=[c*y-s*z for y,z in zip(a,b)]
        U[j]=[s*y+c*z for y,z in zip(a,b)]
    S=P=F(0)
    for r in range(4):
        lo,hi=range(r+1),range(r+1,5)
        up=sum(U[i][j]**2 for i in hi for j in lo)
        down=sum(U[i][j]**2 for i in lo for j in hi)
        assert up==down
        gap=grid[r+1]-grid[r]
        S+=gap*up
        P+=gap*sum(occ[j]*U[i][j]**2+occ[i]*U[j][i]**2 for i in hi for j in lo)
    assert 2*S==sum(abs(x-y)*U[i][j]**2 for i,x in enumerate(grid) for j,y in enumerate(grid))
    assert P==sum(abs(x-y)*occ[j]*U[i][j]**2 for i,x in enumerate(grid) for j,y in enumerate(grid))
    assert min(S,P)>=sum(abs(x)*U[i][2]**2 for i,x in enumerate(grid))
    count+=1
print(count,'exact directed cut and transport checks')
