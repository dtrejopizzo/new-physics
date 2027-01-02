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
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mv(m,v):return [dot(r,v) for r in m]
def solve(a,b):
    a=[r+[z] for r,z in zip(a,b)]
    for j in range(len(a)):
        a[j]=[x/a[j][j] for x in a[j]]
        for i in range(len(a)):
            if i!=j:a[i]=[x-a[i][j]*y for x,y in zip(a[i],a[j])]
    return [r[-1] for r in a]

N=32
R=range(N)
def mat(f):return [[float(sum(f(i+k,j+l) for k in (0,2) for l in (0,2))) for j in R] for i in R]
g=mat(G);a=mat(A)
def col(j):
    z=coefficients(j)
    return [float(overlap(i,z)+overlap(i+2,z)) for i in R]
u=[(7*x+24*y)/25 for x,y in zip(col(1),col(9))]
v=col(3)
c=[[.8*(a[i][j]+(u[i]*u[j]+v[i]*v[j])/2) for j in R] for i in R]
C=[[(-1)**(i//2)*(2*i+3) if i%2==k else 0 for i in R] for k in range(2)]
def constrained(m,b):
    return solve([r+[s,t] for r,s,t in zip(m,*C)]+[r+[0,0] for r in C],b+[0,0])[:N]
def norm(x):return [t/dot(x,mv(g,x))**.5 for t in x]
def design(pen):
    x=norm(constrained(g,u))
    for _ in range(10):
        h=mv(g,x);w=mv(c,x);s=dot(w,x);t=dot(h,x)
        m=[[s*g[i][j]+(t-2*s)*c[i][j]-h[i]*w[j]-w[i]*h[j]+2*w[i]*w[j]+h[i]*h[j]+(pen*8*(2*i+3)*(2*j+3)*(min(i,j)+1)*(min(i,j)+2)*(-1)**((i-j)//2) if (i-j)%2==0 else 0) for j in R] for i in R]
        y=constrained(m,[u[i]*dot(x,v)-v[i]*dot(x,u) for i in R])
        x,prev=norm(y),x
    k=dot(x,mv(g,prev))
    y=norm([t-k*z for t,z in zip(prev,x)])
    l,m,r=dot(x,mv(c,x)),dot(y,mv(c,y)),dot(x,mv(c,y))
    d=(dot(x,u)*dot(y,v)-dot(x,v)*dot(y,u))**2
    one=l+m-2*(l*m-r*r)+.32*d
    print(pen,round(.64*d/one,7),round(d,7),round(one,7))
    return [[round(t*10**7) for t in row[:-2]] for row in (x,y)]
for pen in (0,1e-12,1e-11,1e-10,3e-10,1e-9,3e-9,1e-8,3e-8):
    raw=design(pen)
    if pen==3e-10:print("short=",raw)
