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
    assert norm(sum(L,[]))<3
    vals=list(map(Q,[A[i][i] for i in R]))
    good=False
    for i,x in enumerate(vals):
        v=[Q(r[i]) for r in V]
        assert abs(sum(y*y for y in v)-1)<F(1,10**8)
        assert norm([y-x*z for y,z in zip(mv(L,v),v)])<F(1,10**8)
        gap=min(abs(x-y) for j,y in enumerate(vals) if i!=j)
        pf=abs(v[0]*v[5]-v[1]*v[4]+v[2]*v[3])
        assert gap>F(6,100)
        good |= gap>F(126,1000) and pf>F(41,100)
    assert good
    print('centered index',d,'certified')
for d in (1,2):certify(d)

eps=F(1,100000)
err=(F(1,10**8)+8*eps)/F(12,1000)+F(2,10**8)
assert err<F(7,1000)
assert F(3,2)*err/(F(126,1000)-err)+F(1,10**7)<F(9,100)
bound=F(6,1000)*F(11,100)**2*F(32,100)**2
assert bound>F(7,10**6)
print('Fisher loss at least',bound)
p0=F(1,5)-F(4,10**5)
z=400000*F(8,10**5)**2/(p0*(1-p0))
assert z/(1-z)<F(4,100)
print('two-point TV below 1/10')

