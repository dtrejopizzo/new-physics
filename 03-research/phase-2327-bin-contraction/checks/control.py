from fractions import Fraction as F
from itertools import product
count=0
for i,j in product(range(4),repeat=2):
    a=[[(x+i*t)%5-2 for t in range(3)] for x in range(7)]
    b=[[(x*j+t+1)%7-3 for t in range(4)] for x in range(7)]
    u,v=[2,-3,1],[1,4,-2,3]
    for cut in range(8):
        direct=sum(sum(c*d for c,d in zip(a[x],u))*sum(c*d for c,d in zip(b[x],v)) for x in range(cut,7))
        rows=[[sum(a[x][l]*b[x][r] for x in range(cut,7)) for r in range(4)] for l in range(3)]
        assert direct==sum(u[l]*sum(c*d for c,d in zip(rows[l],v)) for l in range(3))
        count+=1
print("projections",count)
count=0
for p,b in product(range(31),range(61)):
    x,y=F(p,120),F(b,120)
    for j in range(1,31):
        a=F(j,60)
        t=min(F(1,6),2*a/5)
        if 3*x+y<=F(1,2) and 2*x+y<=F(2,5):
            assert F(1,2)-2*x-(1-a)*y>=t
            assert F(2,5)-x-(1-a)*y>=t
        else:
            assert x+a*y>=t
        count+=1
print("allocation",count)
