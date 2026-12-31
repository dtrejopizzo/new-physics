from fractions import Fraction as F
from itertools import product
# A monotone rational vacancy staircase, primitive evaluated at its nodes.
x=[0,1,2,4]
v=[F(0),F(1,2),F(3,4),F(7,8)]
G=[F(0),F(1,2),F(9,8),F(11,4)]
D=[[G[i]-G[j]-v[j]*(x[i]-x[j]) for j in range(4)] for i in range(4)]
assert all(d>=0 for row in D for d in row)
count=0
for angles in product([F(-1),F(-1,3),F(1,4),F(2)],repeat=5):
    U=[[F(i==j) for j in range(4)] for i in range(4)]
    for (i,j),t in zip([(0,1),(1,2),(2,3),(0,3),(1,3)],angles):
        c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
        a,b=U[i],U[j]
        U[i]=[c*y-s*z for y,z in zip(a,b)]
        U[j]=[s*y+c*z for y,z in zip(a,b)]
    out=[sum(r*r*h for r,h in zip(row,v)) for row in U]
    E=sum(w*(y-z) for w,y,z in zip(x,v,out))
    assert E==sum(U[i][j]**2*D[i][j] for i,j in product(range(4),repeat=2))
    assert E>=sum(G[i]*U[i][0]**2 for i in range(4))
    assert sum(v[1:])-sum(out[1:])==out[0]
    for i in range(1,4):
        l=sum(U[i][j]*v[j]*U[0][j] for j in range(4))
        rem=sum(U[i][j]*(v[j]-v[i])*U[0][j] for j in range(1,4))
        assert l==rem-v[i]*U[i][0]*U[0][0]
        assert rem**2<=2*out[0]*sum(U[i][j]**2*(v[j]-v[i])**2 for j in range(1,4))
    count+=1
print(count,'exact four-level redistribution identities')
