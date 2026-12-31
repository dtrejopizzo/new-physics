# Gaussian integers, all operations below exact in binary64
from fractions import Fraction as F
I = ((1,0),(0,1))
U = ((1j,0),(0,-1j))
V = ((0,1j),(1j,0))
def adj(A):
    return tuple(tuple(z.conjugate() for z in row) for row in zip(*A))
def diff(A,B):
    return tuple(tuple(x-y for x,y in zip(a,b)) for a,b in zip(A,B))
def join(A,B):
    return tuple(a+b for a,b in zip(A,B))
def mul(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(a,b)) for b in zip(*B)) for a in A)
T = join(diff(I,V),diff(adj(U),I))
S = join(diff(U,I),diff(I,adj(V)))
assert mul(T,adj(T)) == mul(S,adj(S)) == ((4,0),(0,4))
C = mul(T,adj(S))
assert sum((z*z.conjugate()).real for row in C for z in row) == 24
loss = F(24,16*8)
assert (2-loss)**2 > 3
print('iZ,iX: defect >=',loss,'and exact defect 2-sqrt(3) is larger')
