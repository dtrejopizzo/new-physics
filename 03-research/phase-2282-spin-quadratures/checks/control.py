from fractions import Fraction as F
from itertools import product
# Complex integer Pauli entries in {0,1,-1,i,-i}, all arithmetic exact.
X=[[0,1],[1,0]]
Y=[[0,-1j],[1j,0]]
Z=[[1,0],[0,-1]]
I=[[1,0],[0,1]]
zero=[[0,0],[0,0]]
def compress(a,b):
    return [[a[i][j]*b[1-i][1-j] for j in range(2)] for i in range(2)]
assert compress(Y,X)==Y and compress(Z,I)==Z
assert all(compress(a,b)==zero for a,b in [(I,X),(Y,I),(Z,X)])
for g,k in [(F(3,5),F(4,5)),(F(4,5),F(3,5))]:
    for c,s in [(F(5,13),F(12,13)),(F(1),F(0))]:
        probs={(r,y,z):(1+r*y*g*c+z*k*s)/8 for r,y,z in product((-1,1),repeat=3)}
        assert sum(probs.values())==1 and min(probs.values())>=0
        assert sum(p*r*y/g for (r,y,z),p in probs.items())==c
        assert sum(p*z/k for (r,y,z),p in probs.items())==s
a,b=F(1,8),F(1,6)
gp2=F(1,4)*(1+b*b)/(1+a*a)
kp2=gp2*a*a/(b*b)
assert gp2+kp2<1 and gp2/(1+b*b)==F(1,4)/(1+a*a)
assert kp2*b*b/(1+b*b)==F(1,4)*a*a/(1+a*a)
for j in range(1,65):
    n=j**5
    assert F(j*j,n//j)==F(1,j*j)
    assert F(n,2*128**2*j**5)<F(1,16)
print('five Pauli compressions, four exact score laws, gain collision, 64 rate balances pass')
