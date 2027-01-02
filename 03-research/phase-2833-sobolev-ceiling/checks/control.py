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
from math import sqrt,isqrt
n=48
def mv(a,x):return [dot(row,x) for row in a]
I=range(n)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def transpose(A):return list(zip(*A))
def eig(mat):
    a=[list(map(float,row)) for row in mat]
    P=[[float(i==j) for i in I] for j in I]
    for _ in range(20):
        for i in I:
            for j in range(i):
                if abs(a[i][j])<1e-18:continue
                u=(a[j][j]-a[i][i])/(2*a[i][j])
                t=(1 if u>=0 else -1)/(abs(u)+sqrt(1+u*u))
                c=1/sqrt(1+t*t);s=t*c
                for r in [P,a]:
                    r[i],r[j]=([c*x-s*y for x,y in zip(r[i],r[j])],[s*x+c*y for x,y in zip(r[i],r[j])])
                for r in a:r[i],r[j]=c*r[i]-s*r[j],s*r[i]+c*r[j]
    return P,[a[i][i] for i in I]
def product(a,b):
    bt=transpose(b)
    return [mv(bt,x) for x in a]
def congr(a,b):return product(product(a,b),transpose(a))
def D(i):return 4*(2*i+3)
def H0(i,j):
    g=sum(G(i+u,j+v) for u in (0,2) for v in (0,2))
    d=D(i) if i==j else 0
    return F(4,5)*((F(245,16)**2+omega**2)*g-4*omega*int(abs(i-j)==1)+d)/(F(147,8)*F(49,4))
K=6*n
v,w=[[overlap(i,z)+overlap(i+2,z) if i<=70 else F(0) for i in range(K)] for z in co]
def M0(i,j):
    sea=sum(A(i+u,j+t) for u in (0,2) for t in (0,2))
    return F(16,25)*(sea+(v[i]*v[j]+w[i]*w[j])/2)
H=[[float(H0(i,j)) for j in I] for i in I]
M=[[float(M0(i,j)) for j in I] for i in I]
P,r=eig(H)
P=[[x/sqrt(t) for x in row] for row,t in zip(P,r)]
B,d=eig(congr(P,M))
B=product(B,P)
x,y=[mv(B,list(map(float,l))) for l in (v,w)]
L=[[.64*(x[i]*y[j]-y[i]*x[j])/max(1e-10,d[i]+d[j]-2*d[i]*d[j]) for j in I] for i in I]
T=10**20
Z=congr(transpose(B),L)
Z=[[round(T*(Z[i][j]-Z[j][i])/2) for j in I] for i in I]
assert all(Z[i][j]==-Z[j][i] for i in I for j in I)
J=range(K)
h=[[int(H0(i,j)*T) for j in I] for i in J]
m=[[int(M0(i,j)*T) for j in I] for i in J]
q=product(product(m,Z),transpose([[x-y for x,y in zip(a,b)] for a,b in zip(h,m)]))
def Q(i,j):return q[i][j]-q[j][i]
def N(i,j):return int(F(16,25)*(v[i]*w[j]-w[i]*v[j])*T)
cs=F(sum(Z[i][j]*Q(i,j) for i in I for j in range(i)),T**4)
P=product(Z,transpose([[x-2*y for x,y in zip(a,b)] for a,b in zip(h,m)]))
def root(t):return F(isqrt(int(t*10**40))+1,10**20)
fac1=root(sum(F(sum(abs(row[i]) for row in P)**2,D(i)) for i in J)/T**4)
fac2=F(sum(abs(z) for row in Z for z in row),T)
assert n==48 and K==288 and fac2<21
assert 8*F(7**71,fac(71))+4*3**7*(F(15**170,fac(170))+F(85,10**35)+F(5,10**39))+2*3**7*F(1,10**30)+F(71,10**22)+F(30*3**7,10**39)<F(1,10**19)
assert max(abs(x) for row in h+m for x in row)<10*T
assert max(map(abs,v+w))<2
alpha=F(22,10000)
lam=F(245,16)
assert F(4,5)/(F(147,8)*F(49,4))*lam**2/(lam**2+omega**2)>alpha
assert F(16,25)*2*(4+F(6,K))*(4*(n-1)+6)/(3*(1-F((n+1)*(n+2),K*K))**3)<400
tail=F(400**2,80*(K-1)**10)
res2=sum(F((N(i,j)*T**2-Q(i,j))**2,D(i)*D(j)*T**6) for i in J for j in range(i))
local=root(res2)+K*F(1,10**14)
remote=root(tail)*(fac1+F(1,10**10))+2*tail*fac2+F(1,10**12)
eps=(local+remote)/alpha
cost=cs+F(1,10**12)
assert cost>0 and cost<F(34,1000)
r=((root(cost)+root(cost+20*eps))/2)**2
info=r/(1+r/2)
print('dual cost upper trillionths',int(cost*10**12)+1)
print('local and remote residual upper trillionths',*[int(t/alpha*10**12)+1 for t in (local,remote)])
print('continuum upper billionths',int(info*10**9)+1)
assert info<F(332,10000)
def solve(a,b):
    z=[row+[t] for row,t in zip(a,b)]
    for i in range(n):
        assert z[i][i]>0
        z[i]=[v/z[i][i] for v in z[i]]
        for j in range(n):
            if i!=j:
                z[j]=[v-z[j][i]*q for v,q in zip(z[j],z[i])]
    return [row[-1] for row in z]
def norm(x):
    d=sqrt(dot(x,mv(H,x)))
    return [v/d for v in x]
def step(x):
    a=mv(H,x);b=mv(M,x);m=dot(x,b)
    R=[dot(x,v)*t-dot(x,w)*s for s,t in zip(v,w)]
    mat=[[m*H[i][j]+(1-2*m)*M[i][j]-a[i]*b[j]-b[i]*a[j]+2*b[i]*b[j]+a[i]*a[j] for j in range(n)] for i in range(n)]
    y=solve(mat,R)
    return norm([u-dot(a,y)*t for u,t in zip(y,x)])
v,w=list(map(float,v[:n])),list(map(float,w[:n]))
x=norm(solve(H,v))
for _ in range(15):x=step(x)
y=step(x)
X,Y=[[F(round(z*10**12),10**12) for z in row] for row in (x,y)]
assert sum(map(abs,X+Y))<100
def form(mat):
    return [F(dot(a,mv(mat[:n],b)),T) for a,b in [(X,X),(Y,Y),(X,Y)]]
a,b,c=form(h)
u0,u1,u2=form(m)
assert max(map(abs,[a,b,c,u0,u1,u2]))<2 and a*b-c*c>F(99,100)
base=u0*b+u1*a-2*u2*c-2*(u0*u1-u2*u2)
sig=abs(sum((X[i]*Y[j]-X[j]*Y[i])*N(i,j) for i in I for j in range(i)))/T
assert sig>F(1,100) and base>0
ratio=(sig-F(1,10**11))**2/(base+F(1,10**10))
lower=ratio/(1+ratio/2)
print('ideal witness lower billionths',int(lower*10**9))
assert lower>F(98,100)*info
assert lower>F(3304286,10**8) and info<F(3318174,10**8)
assert lower>F(995,1000)*info
