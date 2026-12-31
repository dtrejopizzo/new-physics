from itertools import combinations, permutations, product
from fractions import Fraction as F
from collections import defaultdict

class Z(tuple):
    def __add__(a,b):
        return Z(x+y for x,y in zip(a,b))
    def __neg__(a):
        return Z(-x for x in a)
    def __sub__(a,b):
        return a+-b
    def __mul__(a,b):
        c=[0]*4
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y:c[(i+j)%4]+=x*y*(1 if i+j<4 else -1)
        return Z(c)
    def star(a):
        return Z((a[0],-a[3],-a[2],-a[1]))
    def inv(a):
        b=a.star()
        c=a*b
        d=b*Z((c[0],-c[1],c[2],-c[3]))
        w=a*d
        assert w[0] and not any(w[1:])
        return Z(F(x,w[0]) for x in d)
zero=Z((0,0,0,0))
one=Z((1,0,0,0))
roots=[one]
for i in range(7):roots.append(roots[-1]*Z((0,1,0,0)))
def det(rows,cols):
    ans=zero
    for p in permutations(range(4)):
        k=sum(rows[i]*cols[p[i]] for i in range(4))
        s=sum(i>j for i,j in combinations(p,2))
        ans=ans+roots[(k+4*s)%8]
    return ans
def solve(A):
    n=len(A)
    piv=[]
    for j in range(n):
        k=len(piv)
        h=next((i for i in range(k,n) if A[i][j]!=zero),None)
        if h is None:continue
        A[k],A[h]=A[h],A[k]
        u=A[k][j].inv()
        A[k]=[u*x for x in A[k]]
        for i in range(n):
            if i!=k and A[i][j]!=zero:
                u=A[i][j]
                A[i]=[x-u*y for x,y in zip(A[i],A[k])]
        piv.append(j)
    assert all(row[-1]==zero for row in A[len(piv):])
    sol=[zero]*n
    for i,j in enumerate(piv):sol[j]=A[i][-1]
    return sol
def calc(pairs,anc):
    blocks=defaultdict(list)
    for rows in combinations(range(8),4):
        key=tuple(sum((i>>bit)&1 for i in rows if i//4==s) for s in range(2) for bit in range(2))
        blocks[key].append([det(rows,c+anc) for c in product(*pairs)])
    assert sum((x*x.star() for C in blocks.values() for row in C for x in row),zero)==Z((4*8**4,0,0,0))
    for axis in range(2):
        tot=zero
        for C in blocks.values():
            n=len(C)
            idx=list(product(range(n),repeat=2))
            R={(i,j):sum((x*y.star() for x,y in zip(C[i],C[j])),zero) for i,j in idx}
            D={(i,j):sum((C[i][k]*C[j][k^b].star()*roots[(2 if k&b else 6) if axis else 0] for b in (1,2) for k in range(4)),zero) for i,j in idx}
            def entry(i,j,k,l):
                return (R[i,k] if l==j else zero)+(R[l,j] if k==i else zero)
            M=[[entry(i,j,k,l) for k,l in idx]+[D[i,j]+D[i,j]] for i,j in idx]
            X=solve(M.copy())
            assert all(sum((x*y for x,y in zip(row,X)),zero)==row[-1] for row in M)
            tot=tot+sum((D[j,i]*x for (i,j),x in zip(idx,X)),zero)
        print(pairs,axis,*[F(x,8*8**4) for x in tot])
calc(((0,4),(1,5)),(2,6))
calc(((0,1),(2,3)),(4,5))
a=F(244697,434560)+F(3605473,4432512)
b=F(81,6208)-F(1,388)
assert b>0 and F(139,100)<a+b*F(1414,1000)<a+b*F(1415,1000)<F(140,100)
print('adjacent trace between 1.39 and 1.40')
