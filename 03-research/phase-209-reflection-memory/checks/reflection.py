# Exact finite covariance model for a sign and coarse-graining check.
from itertools import product
from fractions import Fraction as F
def det(A):
    A=[row[:] for row in A]
    v=F(1)
    for j in range(len(A)):
        i=next((i for i in range(j,len(A)) if A[i][j]),None)
        if i is None: return F(0)
        if i!=j: A[i],A[j]=A[j],A[i]; v=-v
        d=A[j][j]
        v*=d
        for i in range(j+1,len(A)):
            r=A[i][j]/d
            for k in range(j+1,len(A)): A[i][k]-=r*A[j][k]
    return v
m=4
A=[[F(1,2) if i==j else F(1,50) for j in range(m)] for i in range(m)]
B=[[F(1,10*(i+j+1)) for j in range(m)] for i in range(m)]
# Rephase the late modes to make the off-diagonal block real.
K=[[A[i][j] if i<m and j<m else
    (int(i==j)-A[i-m][j-m] if i>=m and j>=m else B[i%m][j%m])
    for j in range(2*m)] for i in range(2*m)]
for i,row in enumerate(K):
    assert sum(abs(x) for j,x in enumerate(row) if j!=i)<F(1,2)
labels=list(product(range(3),repeat=2))
def index(S):
    return labels.index(tuple(sum(i//2==a for i in S) for a in range(2)))
sets=[[i for i in range(m) if w>>i&1] for w in range(2**m)]
R=[[F(0) for _ in labels] for _ in labels]
for I in sets:
    for J in sets:
        S=I+[m+j for j in J]
        x=det([[K[i][j] if i<m else int(i==j)-K[i][j] for j in S] for i in S])
        R[index(I)][index(J)]+=x
assert R==list(map(list,zip(*R)))
assert all(det([row[:n] for row in R[:n]])>0 for n in range(1,10))
print('four modes per half, nine independent total-count functions')
