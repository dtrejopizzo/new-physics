from fractions import Fraction as F
from math import factorial, lcm
n=80
assert 16*F(16**(n+1),factorial(n+1))<F(1,10**14)
def integral(i):
    return F(2,i+1) if i%2==0 else F(0)
def inertia(par,t):
    ids=list(range(par,n+1,2))
    G=[[integral(i+j) for j in ids] for i in ids]
    C=[[F((-1)**((i+j)//2+j)*8**(i+j+1),(i+j+1)*factorial(i)*factorial(j))
        if i+j<=n else F(0) for j in ids] for i in ids]
    def mul(A,B):
        return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
    M=mul(mul(G,C),G)
    H=[[x-t*y for x,y in zip(r,s)] for r,s in zip(M,G)]
    d=lcm(*(x.denominator for r in H for x in r))
    A=[[int(d*x) for x in r] for r in H]
    prev=1
    pos=0
    for k in range(len(ids)):
        pivot=A[k][k]
        assert pivot
        pos+=pivot*prev>0
        for i in range(k+1,len(ids)):
            for j in range(i,len(ids)):
                q,r=divmod(pivot*A[i][j]-A[i][k]*A[k][j],prev)
                assert not r
                A[i][j]=A[j][i]=q
        prev=pivot
    return pos
counts=[inertia(p,F(21,10)) for p in [0,1]]
print("parity counts above 2.1",counts)
assert sum(counts)>=5
assert (F(21,10)-F(1,10**14))/F("3.15")-F(1,24)>F('.60')
assert F('.079')**2<F(1,16*10)
assert F('.099')**2<F(1,16*6)
