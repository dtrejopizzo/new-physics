from fractions import Fraction as F
from itertools import combinations,product
k=F(25,199)
u0=(2-k)/(3-2*k)
def K(u):return (u-F(1,2))*u/(1+k*(2*u-1))
def N(u):return u*(1-u)/(2*(1-k*u))
assert K(u0)==N(u0)
u=F(11,20)
assert K(u)<N(u)
print('cap and symmetric endpoint',u0,(4*u0-1)/3)
print('TV coefficient',6*(1-k)*K(u))
# Householder orthogonal basis. Code columns (3a+4i e)/5,b,c,d.
R=range(5)
v=[1,2,3,4,5]
U=[[int(i==j)-F(2*v[i]*v[j],55) for j in R] for i in R]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
assert all(dot(a,b)==(i==j) for i,a in enumerate(U) for j,b in enumerate(U))
for x,y in product((1,-1),repeat=2):
    if (x,y)!=(1,1):
        r=[a*b for a,b in zip(U[0],[x,y,1,1,1])]
        assert all(abs(dot(r,t))<1 for t in U)
def dist(x,y):
    results=[]
    for r,t in combinations(U,2):
        def h(i,j):
            sign=[x,y,1,1,1]
            return (r[i]*t[j]-r[j]*t[i])*sign[i]*sign[j]*(-1 if {i,j}=={0,1} else 1)
        m=sum(F(9,25)*h(0,j)**2+F(16,25)*h(4,j)**2 for j in (1,2,3))
        m+=sum(h(i,j)**2 for i,j in combinations((1,2,3),2))
        results.append(m/6)
    assert sum(results)==1
    return results
assert all(dist(x,y)==dist(1,1) for x,y in product((1,-1),repeat=2))
print('ten asymmetric outcomes, four identical calibration laws')

