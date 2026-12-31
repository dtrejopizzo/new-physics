from fractions import Fraction as F
from itertools import product
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
rows=[(a,b,a*b) for a,b in product((-1,1),repeat=2)]
for i,j in product(range(4),repeat=2):
    assert sum((1,*r)[i]*(1,*r)[j] for r in rows)==4*(i==j)
# Signal coordinates represented as z_j/sqrt(2), score outputs in those units.
for x,y in product(range(-3,4),repeat=2):
    z=(F(x,8),F(y,8))
    if 2*dot(z,z)>1:
        continue
    for a,b,c in rows:
        w=F(3,8)+F(c,16)+(a*z[0]+b*z[1])/8
        assert 0<=w<=1
    for g in (F(0),F(1,3),F(49,50),F(1)):
        means=[F(-1,10)+g*(a*z[0]+b*z[1]+F(c,2))/25 for a,b,c in rows]
        assert [sum(25*r[j]*v for r,v in zip(rows,means))/4 for j in range(3)]==[g*z[0],g*z[1],g/2]
risk=F(3432,100000)/F(49,50)**2
assert risk<F(36,1000)
print("orthogonal columns; 49 disk points x 4 gains; risk upper",risk)
