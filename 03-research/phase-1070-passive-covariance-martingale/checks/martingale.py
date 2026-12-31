from fractions import Fraction as F
from itertools import permutations, product
def det(A):
    return sum((-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])*
               prod(A[i][j] for i,j in enumerate(p)) for p in permutations(range(len(A))))
def prod(xs):
    v=1
    for x in xs:
        v*=x
    return v
# Real reduced orbital basis (a,b), score L/i=[[0,-1/2],[1/2,0]]
# u=(a+b)/sqrt(2), hidden partner maximally mixed
for q in (F(-1,2),F(0),F(3,10),F(1,2)):
    f=[[int(i==j)+2*q for j in range(2)] for i in range(2)]
    assert (f[0][1]+f[1][0])/2==2*q
# All minors for a rank-one line in a 4-mode contraction
v=[1,2,-1,1]
sets=[tuple(i for i,x in enumerate(b) if x) for b in product((0,1),repeat=4)]
n=0
for I,J in product(sets,repeat=2):
    if len(I)!=len(J):
        continue
    def minor(t):
        return det([[F(i+1,6)*int(i==j)+F(t*v[i]*v[j],60) for j in J] for i in I])
    assert minor(-1)+minor(1)==2*minor(0)
    n+=1
print('block coefficients 4, affine minors',n)
# Cauchy bound for a rank-one Hermitian increment
for k in range(4):
    assert sum((v[k]*a)**2 for a in v)==v[k]**2*sum(a*a for a in v)
