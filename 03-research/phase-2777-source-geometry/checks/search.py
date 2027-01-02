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

N=22
R=range(N)
def mat(f):return [[float(sum(f(i+k,j+l) for k in (0,2) for l in (0,2))) for j in R] for i in R]
g=mat(G);a=mat(A)
table=[]
for j in (1,3,5,7,9):
    c=coefficients(j)
    table.append([float(overlap(i,c)) for i in range(N+2)])
def test(U,V):
    u,v=[[b[i]+b[i+2] for i in R] for b in (U,V)]
    def gram(x,y):return sum(x[i]*y[i]*(2*i+1) for i in range(N))
    def sea(x,y):return sum(x[i]*y[j]*(2*i+1)*(2*j+1)*aa[i][j] for i in R for j in R)
    h,k,z=gram(U,U),gram(V,V),gram(U,V)
    d=h*k-z*z
    l,m,r=.8*(sea(U,U)+(h*h+z*z)/2),.8*(sea(V,V)+(k*k+z*z)/2),.8*(sea(U,V)+z*(h+k)/2)
    oracle=.64*d/((l*k+m*h-2*r*z-2*(l*m-r*r))/d+.32*d)
    c=[[.8*(a[i][j]+(u[i]*u[j]+v[i]*v[j])/2) for j in R] for i in R]
    x=solve(g,u)
    for _ in range(5):
        h=mv(g,x);w=mv(c,x);s=dot(w,x);t=dot(h,x)
        m=[[s*g[i][j]+(t-2*s)*c[i][j]-h[i]*w[j]-w[i]*h[j]+2*w[i]*w[j]+h[i]*h[j] for j in R] for i in R]
        y=solve(m,[u[i]*dot(x,v)-v[i]*dot(x,u) for i in R])
        f=.64*(dot(x,v)*dot(y,u)-dot(x,u)*dot(y,v))
        y=[z/dot(y,mv(g,y))**.5 for z in y]
        x,prev=y,x

    return oracle,f/(1+f/2),[[round(z*10**7) for z in b] for b in (x,prev)]
aa=[[float(A(i,j)) for j in R] for i in R]
for j in (0,1):
    for t in (0,.25,.5,.75,1,1.5,2,3,4,6,8):
        u=[((1-t*t)*x+2*t*y)/(1+t*t) for x,y in zip(table[j],table[4])]
        o,v,b=test(u,table[1-j])
        print(j,t,round(o,5),round(v,5),round(v/o,4))
        if j==0 and t==.75:print(b)
