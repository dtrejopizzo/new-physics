from fractions import Fraction as F
from itertools import combinations
M=((1,0,1,0),(0,1,0,1),(1,0,-1,0),(0,1,0,-1))
def minor(i,j,a,b):return M[i][a]*M[j][b]-M[i][b]*M[j][a]
for sign in (1,-1):
    for i,j in combinations(range(4),2):
        entry=minor(i,j,0,3)+sign*minor(i,j,1,2)
        if entry: assert (i//2==j//2)==(sign==-1)
for r in (F(0),F(1,100)):
    info=[]
    for q in (F(3,8),F(1,8)):
        p=F(1,2)-q
        assert 2*(p+q)==1
        info.append([(1-r)**2*q*q/(2*(q+k*p*r+k*q*r*r)) for k in (4,8)])
    print(r,info,info[0][1]/info[1][0])
    assert (info[0][1]>3*info[1][0]) if r else (info[0][1]==3*info[1][0])
