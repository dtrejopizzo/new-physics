from itertools import combinations
W=list(combinations(range(4),2))
R=range(6)
def tr(A):return list(zip(*A))
def solve(A,b=None):
    n=len(A)
    M=[list(row)+[0 if b is None else b[i]] for i,row in enumerate(A)]
    piv=[]
    for j in range(n):
        r=len(piv)
        h=next((k for k in range(r,n) if M[k][j]%p),None)
        if h is None:continue
        M[r],M[h]=M[h],M[r]
        f=pow(M[r][j],-1,p)
        M[r]=[x*f%p for x in M[r]]
        for k in range(n):
            if k!=r and M[k][j]%p:
                M[k]=[(x-M[k][j]*y)%p for x,y in zip(M[k],M[r])]
        piv.append(j)
    if b is not None:
        if len(piv)==n:return [row[-1] for row in M]
    elif len(piv)==n-1:
        j=next(iter(set(range(n))-set(piv)))
        v=[0]*n
        v[j]=1
        for k,i in enumerate(piv):v[i]=-M[k][j]%p
        return v

def witness(d):
    half=pow(2,-1,p)
    a=2*pow(5,-1,p)%p
    b=a*half%p
    q=a+b
    def amp(j):
        w=[1,-1,2,-2]
        u=[x*half*pow(z,j*(w[i]+w[k]),p)%p for x,(i,k) in
           zip([1,s*half,s*half,-s*half,s*half,1],W)]
        U=[[0]*4 for _ in range(4)]
        for x,(i,k) in zip(u,W):U[i][k],U[k][i]=x,-x
        return u,U
    B=[[0]*6 for _ in R]
    for t in (0,d):
        u,U=amp(t)
        v,V=amp(-t)
        Z=[[sum(x*y for x,y in zip(r,c)) for c in V] for r in U]
        for h,(i,j) in enumerate(W):
            for g,(k,l) in enumerate(W):
                D=Z[i][k]*(j==l)-Z[i][l]*(j==k)-Z[j][k]*(i==l)+Z[j][l]*(i==k)
                B[h][g]+=half*((h==g)*b*b*(1-q)**2+a*b*(1-q)*D+a*a*u[h]*v[g])
    A=[];rhs=[]
    for i in R:
        for j in R:
            A.append([((i==k and j//3==l//3)*B[l][j]+(j==l and i//3==k//3)*B[i][k])%p for k in R for l in R])
            rhs.append(2*B[i][j]*(i//3!=j//3)%p)
    L=solve(A,rhs)
    if L is None:return
    for x in range(p):
        M=[[(L[6*i+j]-x*(i==j))%p for j in R] for i in R]
        v=solve(M)
        if not v:continue
        w=solve(tr(M))
        dot=sum(i*j for i,j in zip(v,w))%p
        pf=(v[0]*v[5]-v[1]*v[4]+v[2]*v[3])%p
        if dot and pf:return p,z,s,x,v,dot,pf
for d in (1,2):
    for p in (41,241,281,401,521,601,641,761,881):
        assert all(p%i for i in range(2,p))
        z=next(i for i in range(2,p) if pow(i,5,p)==1)
        s=next(i for i in range(p) if i*i%p==2)
        result=witness(d)
        if result:
            print(d,result)
            break
    else:raise ArithmeticError(d)

