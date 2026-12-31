from fractions import Fraction as F
from itertools import product
# D=2, M=4. Real Weyl basis. Project out a superposition in each bank.
V=[[F((-1)**(b*x)*int(y==(x^a)),2) for x in range(2)]
   for a,b,y in product(range(2),repeat=3)]
def check(t,r):
    loss=0
    for x in range(2):
        z=[[V[2*j+y][x] for y in range(2)] for j in range(4)]
        for y in range(2):
            c=sum(t[j]*z[j][y] for j in range(4))
            for j in range(4): z[j][y]-=c*t[j]
        for row in z:
            c=sum(a*b for a,b in zip(row,r))
            for y in range(2): row[y]-=c*r[y]
        loss+=1-sum(v*v for row in z for v in row)
    assert 0<=loss/2<=F(1,4)+F(1,2)
for signs in product([-1,1],repeat=4):
    for s in [-1,1]:
        check([F(i,2) for i in signs],[F(3,5),F(4*s,5)])
print("32 rotated tail and register projection bounds passed")
