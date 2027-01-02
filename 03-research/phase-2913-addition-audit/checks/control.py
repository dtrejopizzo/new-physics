from fractions import Fraction as F
from itertools import product
# Basis order program 0,1 and occupied background 0,1
v=[0,1,-1,0]
E=[[F(i*j,2) for j in v] for i in v]
assert [[sum(E[i][k]*E[k][j] for k in range(4)) for j in range(4)] for i in range(4)]==E
for r in [F(1,4),F(1,2),F(3,4)]:
 # r is intensity left in the retained background arm
 assert (1-r)*r<=F(1,4)
 weights=[(1-r)*r**n*r**(2-(n+1)) for n in (0,1)]
 assert weights==[(1-r)*r]*2
 print('retention and weights',r,*weights)
print('singlet effect rank-one, trace',sum(E[i][i] for i in range(4)))
