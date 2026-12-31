from fractions import Fraction as F
from itertools import permutations
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def cross(a,b):
    return [a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3)]
u,r,s=[[F(x,3) for x in row] for row in [(2,2,1),(2,-1,-2),(-1,2,-2)]]
assert all(dot(a,a)==1 for a in [u,r,s])
assert dot(u,r)==dot(u,s)==dot(r,s)==0
for i,j,k in permutations([0,1,2]):
    eta=[F(3,5),F(4,5),F(9,10)]
    eta=[eta[i],eta[j],eta[k]]
    for sign in [1,-1]:
        p=[v*v for v in u]
        x=[v*w*F(3,5) for v,w in zip(u,r)]
        y=[-sign*v*w*F(4,5) for v,w in zip(u,s)]
        J=cross(x,y)[2]
        assert J and cross(x,y)==[J]*3
        a,X,Y=[[v*e for v,e in zip(row,eta)] for row in [p,x,y]]
        det=dot(a,cross(X,Y))
        assert det==J*eta[0]*eta[1]*eta[2]
        wr=[v/(2*det) for v in cross(Y,a)]
        wi=[-v/(2*det) for v in cross(a,X)]
        assert dot(wr,a)==dot(wi,a)==dot(wr,Y)==dot(wi,X)==0
        assert dot(wr,X)==-dot(wi,Y)==F(1,2)
print('12 oriented lossy response checks passed')
