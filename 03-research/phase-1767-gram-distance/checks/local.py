from fractions import Fraction as F
from itertools import combinations
from math import prod
t=[(1,0,0),(1,-1,0),(0,0,1),(0,1,-1),(1,1,1)]
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def det(rows):
    (a,b,c),(d,e,f),(g,h,i)=rows
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
pairs=list(zip(t,t[1:4]+t[:1]+t[4:]))
assert all(dot(a,c)*dot(b,d)==0 for (a,b),(c,d) in combinations(pairs,2))
minimum=min(F(det(rows)**2,prod(dot(x,x) for x in rows)) for rows in combinations(t,3))
assert minimum>=F(1,12)
r=(1,2,3)
G=[[14*(i==j)-sum(F(dot(x,r)**2*y[i]*y[j],dot(x,x)*dot(y,y)) for x,y in pairs) for j in range(3)] for i in range(3)]
assert det(G)==F(191,2) and sum(G[i][i] for i in range(3))==19
assert det(G)*4>19**2
R=[(1,0,0),(2,F(1,2),0),(3,0,F(1,2))]
inv=[(1,0,0),(-4,2,0),(-6,0,2)]
assert all(dot(row,col)==(i==j) for i,row in enumerate(inv) for j,col in enumerate(zip(*R)))
norm=sum(dot(x,x) for x in inv)
assert norm==61
print('minimum normalized determinant squared',minimum)
print('support error floor',F(4,19*61*81**2))
