from fractions import Fraction as F
from itertools import product
def mat(a,b,c,d):return ((a,b),(c,d))
I=mat(1,0,0,1)
def mul(A,B):return tuple(tuple(sum(x*y for x,y in zip(a,b)) for b in zip(*B)) for a in A)
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def T(A):return tuple(zip(*A))
X=mat(0,1,1,0)
Z=mat(1,0,0,-1)
def overlap(A,B,p):
    M=mul(T(B),A)
    return det(mat(1-p+p*M[0][0],p*M[0][1],(1-p)*M[1][0],p+(1-p)*M[1][1]))
# Replace swap by a rotation with positive cosine
R=mat(F(3,5),-F(4,5),F(4,5),F(3,5))
for p in (F(4,5),F(9,10)):
    V={(a,b):mul(Z if a else I,R if b else I) for a,b in product((0,1),repeat=2)}
    W={ (a,b):overlap(V[a],V[b],p) for a,b in product(V,repeat=2)}
    assert all(W.values())
    c=[W[((1,b),(0,b))] for b in (0,1)]
    assert c==[2*p-1,-F(7,25)*(2*p-1)]
    print('sea',p,'minimum modulus',min(map(abs,W.values())),'first reciprocal difference',1/c[1]-1/c[0])
for r in range(1,9):
    dif=sum((-1)**(r-sum(t))*prod for t in product((0,1),repeat=r) for prod in [(-1)**sum(t)])
    assert dif==(-2)**r
print('parity inverse degrees 1 through 8')
