from fractions import Fraction as F
from itertools import product
for x in product(range(-2,3),repeat=3):
    B=[[2,1,0],[1,4,-2],[0,-2,3]]
    assert sum(B[i][j]*x[i]*x[j] for i,j in product(range(3),repeat=2))==sum(sum(B[i])*x[i]**2 for i in range(3))-sum(B[i][j]*(x[i]-x[j])**2 for i in range(3) for j in range(i))
    assert sum(sum(a*b for a,b in zip(x,s))**2 for s in product((-1,1),repeat=3))==8*sum(v*v for v in x)
for k in range(1,65):
    K=64
    S=F(K,k)**4
    V=k**3*S
    assert V**2*K**4<=K**10*S
    assert V*K**4<=K**5*S*k*k
print('125 quadratic and sign cases, 64 sketch scales')
