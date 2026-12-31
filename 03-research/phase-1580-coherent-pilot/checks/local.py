from fractions import Fraction as F
from itertools import product, combinations
# In dual-rail order 00,01,10,11. Twice the rotated source matrix
# is computed by integer Hadamard congruence (input scaled by 8).
X=[[0,1],[1,0]]
Y=[[0,-1j],[1j,0]]
Z=[[1,0],[0,-1]]
H=[[1,1],[1,-1]]
def kron(a,b):
 return [[a[i//2][j//2]*b[i%2][j%2] for j in range(4)] for i in range(4)]
def mul(a,b):
 return [[sum(a[i][k]*b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
U=kron(H,[[1,0],[0,1]])
for z in [0,1,1j,-1,-1j]:
 r=[[2,0,0,2*z],[0,1,0,0],[0,0,1,0],[2*z.conjugate(),0,0,2]]
 a=mul(mul(U,r),U)
 for l,b,v in [(X,Z,4),(Z,X,8*z.real),(Z,Y,-8*z.imag)]:
    o=kron(l,b)
    assert sum(mul(a,o)[i][i] for i in range(4))==v
    for w in combinations(range(4),2):
        assert sum(o[2*i+j][2*i+j] for i,j in product(range(2),repeat=2) if i in w and j+2 in w)==0
print('5 disk probes x 3 settings x 6 diagonal pairs OK')
g=(F(2,5)*F(9,10)*F(19,20))**2
assert 4*24*48<68**2
risk=140/(100000*g*g)
assert risk<F(103,1000)
print('scale floor',g,'risk upper',risk)
