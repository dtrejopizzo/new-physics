from fractions import Fraction as F
from itertools import product
from math import prod,comb,factorial
def tv(t):
    return sum(abs(prod(1+x*y for x,y in zip(z,t))-prod(1-x*y for x,y in zip(z,t))) for z in product((-1,1),repeat=len(t)))/2**(len(t)+1)
t=[F(3,4)]*2+[F(1,2)]*2+[F(1,3)]*2
for k in range(1,7):
    u=tv(t[:k])
    assert u>=tv([x*F(4,5) for x in t[:k]])
    c=sum(F(comb(k,j)*j*factorial(2*j),2**(j+1)*factorial(j)) for j in range(1,k+1))
    print(k,u,'Lipschitz',c)
assert tv(t[:2])==t[0] and tv(t[:3])>t[0]
# four real Majoranas, complex structure on adjacent pairs
J=[[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]]
A=[[0,0,1,0],[0,0,0,-1],[-1,0,0,0],[0,1,0,0]]
for i,j in product(range(4),repeat=2):
    assert sum(A[i][l]*J[l][j]+J[i][l]*A[l][j] for l in range(4))==0
    assert sum(A[i][l]*A[l][j] for l in range(4))==-int(i==j)
