from fractions import Fraction as F
from math import comb

# eigenvalues of equal-distance blocks: coefficients for distances 0,2,4
def spectra(m,j):
    d=comb(m,j)
    if d==6:return [(1,4,1)]+[(1,0,-1)]*3+[(1,-2,1)]*2
    return [(1,d-1,0)]+[(1,-1,0)]*(d-1)
def design(k):
    for l in range(k+1):
        for h in range(5-k):
            m,j=4-l-h,k-l
            for co in spectra(m,j):
                yield l,h,m,j,F(comb(4,l)*comb(4-l,h),comb(4,k)),co
def prob(k,t,p):
    b=t*p
    u=t+b
    for l,h,m,j,w,co in design(k):
        yield w*(1-u)**l*b**h*sum(c*t**r*u**(j-r)*(1-b)**(m-j-r)
             for r,c in enumerate(co) if c)
def solve(A,b):
    M=[list(row)+[v] for row,v in zip(A,b)]
    for i in range(5):
        M[i]=[v/M[i][i] for v in M[i]]
        for j in range(5):
            if j!=i:M[j]=[a-M[j][i]*b for a,b in zip(M[j],M[i])]
    return [r[-1] for r in M]
def rows(k,t):
    z=[F(i,4) for i in range(5)]
    A=[[comb(4,r)*p**r*(1-p)**(4-r) for r in range(5)] for p in z]
    return list(zip(*(solve(A,v) for v in zip(*(prob(k,t,p) for p in z)))))
def data(k):
    A=[rows(k,F(2,5)+F(i,100)) for i in range(-2,3)]
    return [(list(p),[F(25,3)*(a-8*b+8*c-d) for a,b,c,d in zip(l,m,n,o)]) for l,m,p,n,o in zip(*map(lambda x:zip(*x),A))]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def lin(A,b):
    M=[r[:]+[x] for r,x in zip(A,b)]
    for i in range(len(M)):
        j=max(range(i,len(M)),key=lambda j:abs(M[j][i]))
        M[j],M[i]=M[i],M[j]
        M[i]=[v/M[i][i] for v in M[i]]
        for j in range(len(M)):
            if j!=i:M[j]=[a-M[j][i]*b for a,b in zip(M[j],M[i])]
    return [r[-1] for r in M]
D=[[(list(map(float,p)),list(map(float,d))) for p,d in data(k)] for k in range(5)]
def run(I):
    m=len(I)-1
    def unpack(z):
        w=[0.]*5
        for j,y in zip(I,z[:m]):w[j]=y
        w[I[-1]]=1-sum(w)
        return w,z[m:]+[-sum(z[m:])]
    def val(z,k=2):
        w,v=unpack(z)
        U=0; G=[0.]*9; M=[[0.]*9 for _ in G]
        for p,d in D[k]:
            f=dot(w,p); s=(dot(w,d)+dot(v,p))/f
            U+=f*s*s
            a=[x-s*y for x,y in zip(d,p)]+p
            a=a[:5]+[x-a[-1] for x in a[5:9]]
            a=[a[j]-a[I[-1]] for j in I[:-1]]+a[5:]
            for j,x in enumerate(d+p[:4]):
                G[j]+=s*(2*x-s*p[j] if j<5 else 2*(x-p[-1]))
            for j,x in enumerate(a):
                for h,y in enumerate(a):M[j][h]+=2*x*y/f
        return U,G,[r[:len(a)] for r in M[:len(a)]]
    def barrier(z,mu):
        w,v=unpack(z)
        if min(w)<=0:return
        G=[0.]*len(z);G[-1]=1.
        M=[[0.]*len(z) for _ in z]
        import math
        B=z[-1]
        def add(h,g):
            for j,x in enumerate(g):
                G[j]-=mu*x/h
                for k,y in enumerate(g):M[j][k]+=mu*(x/h)*(y/h)
        for i in I:
            add(w[i],[float(j==i)-float(i==4) for j in I[:-1]])
            B-=mu*math.log(w[i])
        for k in range(5):
            U,g,H=val(z[:-1],k)
            h=z[-1]-U
            if h<=0:return
            B-=mu*math.log(h)
            add(h,[g[4]-x for x in g[:4]]+[-x for x in g[5:]]+[1.])
            for j,row in enumerate(H):
                for r,x in enumerate(row):M[j][r]+=mu*x/h
        return B,G,M
    z=[.2]*4+[0.]*4+[200.]
    for i in range(12):
        mu=10.**(-i)
        for _ in range(50):
            u,g,H=barrier(z,mu)
            step=lin(H,g)
            if dot(step,g)<1e-16:break
            l=1
            while l>1e-15:
                y=[a-l*b for a,b in zip(z,step)]
                c=barrier(y,mu)
                if c and c[0]<=u-.01*l*dot(step,g):break
                l/=2
            if l<=1e-15:break
            z=y
        print(i,z,[round(mu/(z[-1]-val(z[:-1],k)[0]),6) for k in range(5)])
    print([val(z[:-1],k)[0] for k in range(5)])
    # refine face
    y=[z[3]]+z[4:8]+[.001345]
    for _ in range(5):
        a,b=y[0],y[-1]
        x=[0.,0.,0.,a]+y[1:5]
        u,g,H=val(x,0)
        v,h,K=val(x,2)
        ind=range(3,8)
        G=[b*g[i]+(1-b)*h[i] for i in [3,5,6,7,8]]
        G[0]-=b*g[4]+(1-b)*h[4]
        d=[g[3]-g[4]-h[3]+h[4]]+[g[i]-h[i] for i in range(5,9)]
        M=[[b*H[i][j]+(1-b)*K[i][j] for j in ind]+[d[i-3]] for i in ind]+[d+[0.]]
        step=lin(M,G+[u-v])
        y=[i-j for i,j in zip(y,step)]
    print(y,25/v)
run([0,1,2,3,4])
