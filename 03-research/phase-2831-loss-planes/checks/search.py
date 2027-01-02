from fractions import Fraction as F
from math import factorial as fac,comb
S=10**22
p=F('3.1415926535897932384626433832795028841971')
def coefficients(j):
    t=[F(int(10**35*(-1)**k*(p*j/2)**(2*k)/fac(2*k)),10**35) for k in range(85)]
    m=[sum(a*F(2,2*k+i+1) for k,a in enumerate(t)) if i%2==0 else 0 for i in range(71)]
    m=[F(int(x*10**30),10**30) for x in m]
    return [int(S*p**n/fac(n)*sum(comb(n,i)*F(21,20)**(n-i)*m[i] for i in range(n+1))) for n in range(71)]
def df(n):
    return 1 if n<2 else n*df(n-2)
def overlap(n,c):
    return sum(F(c[k]*fac(k)*(-1)**((k-n)//2),S*df(k-n)*df(k+n+1)) for k in range(n,71,2))
def G(i,j):return F(int(i==j),2*i+1)
def A(i,j):
    if (i-j)%2==0:return G(i,j)/2
    return F([0,-1,0,1][(i-j)%4],i*(i+1)-j*(j+1))/p

u,v,w=map(coefficients,(1,3,9))
co=[[F(7*x+24*y,25) for x,y in zip(u,w)],v]
omega=F("11.8")
import sys
n=int(sys.argv[1]) if len(sys.argv)>1 else 28
short=[[int(i==j) for j in range(n)] for i in range(n)]
raw=[]
for x in short:
    y=x+[0]*4
    for k in (0,1):
        i=len(x)+k
        t0=lambda j:(j+1)*(j+2)
        z=lambda j:(-1)**(j//2)*(2*j+3)
        h=sum(z(j)*x[j] for j in range(k,len(x),2))
        l=sum(z(j)*t0(j)*x[j] for j in range(k,len(x),2))
        y[i]=F(l-h*t0(i+2),z(i)*(t0(i+2)-t0(i)))
        y[i+2]=(-h-z(i)*y[i])/z(i+2)
    raw.append(y)
from math import sqrt
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mv(a,x):return [dot(row,x) for row in a]
def solve(a,b):
    z=[row+[t] for row,t in zip(a,b)]
    for i in range(n):
        assert z[i][i]>0
        z[i]=[v/z[i][i] for v in z[i]]
        for j in range(n):
            if i!=j:
                z[j]=[v-z[j][i]*q for v,q in zip(z[j],z[i])]
    return [row[-1] for row in z]
X=[[float(t) for t in x] for x in raw]
U=[[a+b for a,b in zip(x+[0,0],[0,0]+x)] for x in X]
def compress(f):
    m=[[float(f(i,j)) for j in range(n+6)] for i in range(n+6)]
    return [mv(U,mv(m,x)) for x in U]
S0=compress(G);sea=compress(A)
v,w=[mv(U,[float(overlap(j,z)) for j in range(n+6)]) for z in co]
H=[];M=[]
for i,x in enumerate(X):
    H.append([])
    M.append([])
    for j,y in enumerate(X):
        d=sum(4*(2*k+3)*a*b for k,(a,b) in enumerate(zip(x,y)))
        c=-2*dot(x,U[j][1:])
        H[i].append(.8*((15.3125**2+11.8**2)*S0[i][j]+23.6*c+d)/(2*9.1875*12.25))
        M[i].append(.64*(sea[i][j]+(v[i]*v[j]+w[i]*w[j])/2))
def norm(x):
    d=sqrt(dot(x,mv(H,x)))
    return [v/d for v in x]
def step(x):
    a=mv(H,x);b=mv(M,x);m=dot(x,b)
    R=[dot(x,v)*t-dot(x,w)*s for s,t in zip(v,w)]
    mat=[[m*H[i][j]+(1-2*m)*M[i][j]-a[i]*b[j]-b[i]*a[j]+2*b[i]*b[j]+a[i]*a[j] for j in range(n)] for i in range(n)]
    y=solve(mat,R)
    return norm([u-dot(a,y)*t for u,t in zip(y,x)])
x=norm(solve(H,v))
for _ in range(12):
    x=step(x)
y=step(x)
print([[round(t*1.01e10) for t in z] for z in [x,y]])
