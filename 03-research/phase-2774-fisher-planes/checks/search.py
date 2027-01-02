from fractions import Fraction as F
from math import factorial as fac,comb
S=10**22
p=F('3.1415926535897932384626433832795028841971')
def coefficients(j):
    t=[(-1)**k*(p*j/2)**(2*k)/fac(2*k) for k in range(35)]
    m=[sum(a*F(2,2*k+i+1) for k,a in enumerate(t)) if i%2==0 else 0 for i in range(71)]
    return [int(S*p**n/fac(n)*sum(comb(n,i)*F(21,20)**(n-i)*m[i] for i in range(n+1))) for n in range(71)]
def df(n):
    return 1 if n<2 else n*df(n-2)
def overlap(n,c):
    return sum(F(c[k]*fac(k)*(-1)**((k-n)//2),S*df(k-n)*df(k+n+1)) for k in range(n,71,2))
def G(i,j):return F(int(i==j),2*i+1)
def A(i,j):
    if (i-j)%2==0:return G(i,j)/2
    return F([0,-1,0,1][(i-j)%4],i*(i+1)-j*(j+1))/p
co=list(map(coefficients,(1,3)))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mv(m,v):return [dot(r,v) for r in m]
def solve(a,b):
    a=[r+[z] for r,z in zip(a,b)]
    for j in range(len(a)):
        a[j]=[x/a[j][j] for x in a[j]]
        for i in range(len(a)):
            if i!=j:a[i]=[x-a[i][j]*y for x,y in zip(a[i],a[j])]
    return [r[-1] for r in a]
for N in [12,18,24,32,44]:
    R=range(N)
    def mat(f):return [[float(sum(f(i+k,j+l) for k in (0,2) for l in (0,2))) for j in R] for i in R]
    g=mat(G);a=mat(A)
    u,v=[[float(overlap(i,b)+overlap(i+2,b)) for i in R] for b in co]
    c=[[.8*(a[i][j]+(u[i]*u[j]+v[i]*v[j])/2) for j in R] for i in R]
    x=solve(g,u)
    for _ in range(20):
        h=mv(g,x);w=mv(c,x);s=dot(w,x);t=dot(h,x)
        m=[[s*g[i][j]+(t-2*s)*c[i][j]-h[i]*w[j]-w[i]*h[j]+2*w[i]*w[j]+h[i]*h[j] for j in R] for i in R]
        y=solve(m,[u[i]*dot(x,v)-v[i]*dot(x,u) for i in R])
        f=.64*(dot(x,v)*dot(y,u)-dot(x,u)*dot(y,v))
        y=[z/dot(y,mv(g,y))**.5 for z in y]
        x,prev=y,x
    print(N,f/(1+f/2),[round(sum(abs(z)*i*(i+1) for i,z in enumerate(b+[0,0]))) for b in (x,prev)])
    if N in (18,24,32):print([[round(z*10**7) for z in b] for b in (x,prev)])
