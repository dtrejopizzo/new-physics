from fractions import Fraction as F
from itertools import product
R=range(3)
def add(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def mul(A,B):return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
def tr(A):return sum(A[i][i] for i in range(len(A)))
# Realification of Hermitian basis, diagonal then real and imaginary edges
def basis(i,j,k):
    a=[[F(0)]*6 for _ in range(6)]
    for r in range(2):
        if not k:
            a[i+3*r][j+3*r]=a[j+3*r][i+3*r]=F(1)
        else:
            a[i+3][j]=a[j][i+3]=F(1)
            a[i][j+3]=a[j+3][i]=F(-1)
    return a
edges=[(0,1),(0,2),(1,2)]
B=[basis(i,i,0) for i in R]+[basis(i,j,k) for i,j in edges for k in range(2)]
def mat(v):return [[sum(x*A[i][j] for x,A in zip(v,B)) for j in range(6)] for i in range(6)]
def run(sign):
    # normalized singleton block for a=1/2
    C=[(2,-sign),(1,0),(2,-sign)]
    P=mat([F(1,3)]*3+[F(x,36) for pair in C for x in pair])
    def sld(k):
        d=mat([0]*3+[F(x*((i==k)-(j==k)),36) for (i,j),(u,v) in zip(edges,C) for x in (-v,u)])
        A=[add(mul(P,Z),mul(Z,P)) for Z in B]
        rows=[[tr(mul(Z,Y)) for Y in A]+[2*tr(mul(Z,d))] for Z in B]
        for h,row in enumerate(rows):
            c=row[h]
            row[:]=[x/c for x in row]
            for j,b in enumerate(rows):
                if j!=h:b[:]=[x-b[h]*y for x,y in zip(b,row)]
        L=mat([row[-1] for row in rows])
        assert add(mul(P,L),mul(L,P))==add(d,d)
        return L
    A,D=sld(1),sld(2)
    M=mul(P,mul(A,D))
    return sum(M[i+3][i] for i in R)
x,y=run(1),run(-1)
print('imaginary score traces',x,y)
assert x and x+y==0
words=[z for z in product((-1,1),repeat=4) if z[0]*z[1]*z[2]*z[3]==1]
assert all(sum(z[i]*z[j] for z in words)==0 for i in range(4) for j in range(i))
print('binary aliases',sum(z[0]==1 for z in words))
