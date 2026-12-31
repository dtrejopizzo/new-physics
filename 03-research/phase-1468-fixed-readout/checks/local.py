from fractions import Fraction as F
from math import isqrt, hypot
from itertools import combinations
R=range(6)
W=list(combinations(range(4),2))
T=10**14
def root(n):return F(isqrt(n*T*T),T)
def mat(f):return [[f(i,j) for j in R] for i in R]
def mv(A,v):return [sum(x*y for x,y in zip(r,v)) for r in A]
def norm(v):return F(isqrt(int(sum(x*x for x in v)*T*T))+1,T)
def certify(d):
    u=[F(x,4) for x in [2,root(2),root(2),-root(2),root(2),2]]
    U=[[0]*4 for _ in range(4)]
    for x,(i,j) in zip(u,W):U[i][j],U[j][i]=x,-x
    Z=[mv(U,r) for r in U]
    weights=[1,-1,2,-2]
    h=[weights[i]+weights[j] for i,j in W]
    def entry(m,n):
        i,j=W[m];k,l=W[n]
        D=Z[i][k]*(j==l)-Z[i][l]*(j==k)-Z[j][k]*(i==l)+Z[j][l]*(i==k)
        r=d*(h[m]-h[n])%5
        c=1 if not r else ((1 if r in (1,4) else -1)*root(5)-1)/4
        return c*F(4,625)*((m==n)+5*D+25*u[m]*u[n])
    B=mat(entry)
    S=mat(lambda i,j:B[i][j]*(i//3==j//3))
    D=mat(lambda i,j:B[i][j]-S[i][j])
    # Proposal only
    M=[[float((i==k)*S[l][j]+(j==l)*S[i][k]) for k in R for l in R]+[float(2*D[i][j])] for i in R for j in R]
    for i,row in enumerate(M):
        M[i]=[x/row[i] for x in row]
        for k in range(36):
            if k!=i:M[k]=[x-M[k][i]*y for x,y in zip(M[k],M[i])]
    A=mat(lambda i,j:(M[6*i+j][-1]+M[6*j+i][-1])/2)
    V=mat(lambda i,j:float(i==j))
    for _ in range(120):
        i,j=max(combinations(R,2),key=lambda ij:abs(A[ij[0]][ij[1]]))
        if abs(A[i][j])<1e-13:break
        t=(A[j][j]-A[i][i])/(2*A[i][j])
        t=(1 if t>=0 else -1)/(abs(t)+hypot(1,t))
        c=1/hypot(1,t);s=c*t
        def rotate(H):
            for r in H:r[i],r[j]=c*r[i]-s*r[j],s*r[i]+c*r[j]
        rotate(V);rotate(A)
        A=list(map(list,zip(*A)));rotate(A)
    # Exact checks
    Q=lambda x:F(round(x*10**9),10**9)
    L=mat(lambda i,j:Q((M[6*i+j][-1]+M[6*j+i][-1])/2))
    E=mat(lambda i,j:sum(S[i][k]*L[k][j]+L[i][k]*S[k][j] for k in R)-2*D[i][j])
    assert norm(sum(E,[]))<F(1,10**8)
    assert norm(sum(L,[]))<2
    vals=list(map(Q,[A[i][i] for i in R]))
    margin=F(0)
    for i,x in enumerate(vals):
        v=[Q(r[i]) for r in V]
        assert abs(sum(y*y for y in v)-1)<F(1,10**8)
        assert norm([y-x*z for y,z in zip(mv(L,v),v)])<F(1,10**8)
        gap=min(abs(x-y) for j,y in enumerate(vals) if i!=j)
        pf=abs(v[0]*v[5]-v[1]*v[4]+v[2]*v[3])
        assert gap>F(6,100) and pf>F(1,10)
        margin+=(gap-F(1,10000))**2*(pf-F(1,10000))**2/2
    def cosine(k):
        r=d*k%5
        return 1 if not r else ((1 if r in (1,4) else -1)*root(5)-1)/4
    H=[[Z[i][j]*cosine(weights[i]-weights[j]) for j in range(4)] for i in range(4)]
    def lift(m,n):
        i,j=W[m];k,l=W[n]
        return H[i][k]*(j==l)-H[i][l]*(j==k)-H[j][k]*(i==l)+H[j][l]*(i==k)
    C=mat(lambda i,j:lift(i,j)+F(2,5)*(i==j))
    A=mat(lambda i,j:C[i][j]*(i//3==j//3))
    G=mat(lambda i,j:C[i][j]-A[i][j]-sum(A[i][k]*L[k][j]+L[i][k]*A[k][j] for k in R)/2)
    assert margin>F(53,10000)
    assert norm(sum(G,[]))<F(135,100)
    print('centered index',d,'variance and derivative certified')
for d in (1,2):certify(d)
delta=F(81,100000)
m=F(63,10000)
assert F(4,25)*(F(1,5)-delta)**2>m
r=F(4,25)*delta*(F(136,100)+3*delta)
eps=F(225,100000)
assert r*r<m*eps**2
dist=F(57,10000)
assert dist**2<m*F(53,10000)
other=F(18,100)*4*delta**2/F(199,1000)
gain=dist**2-2*dist*eps-other
assert gain>F(4,10**6)
print('uniform gain exceeds',F(4,10**6))

