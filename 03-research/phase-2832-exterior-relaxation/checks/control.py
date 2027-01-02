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
n=28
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
I=range(n)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mv(a,x):return [dot(row,x) for row in a]
def transpose(A):return list(zip(*A))
def product(a,b):return [mv(transpose(b),x) for x in a]
def congr(a,b):return product(product(a,b),transpose(a))
U=[[a+b for a,b in zip(x+[0,0],[0,0]+x)] for x in raw]
def comp(fn):
    return congr(U,[[fn(i,j) for j in range(n+6)] for i in range(n+6)])
g=comp(G);sea=comp(A)
v,w=[mv(U,[overlap(j,z) for j in range(n+6)]) for z in co]
H=[];M=[]
for i,x in enumerate(raw):
    H.append([]);M.append([])
    for j,y in enumerate(raw):
        d=sum(4*(2*k+3)*a*b for k,(a,b) in enumerate(zip(x,y)))
        c=-2*dot(x,U[j][1:])
        H[i].append(F(4,5)*((F(245,16)**2+omega**2)*g[i][j]+2*omega*c+d)/(F(147,8)*F(49,4)))
        M[i].append(F(16,25)*(sea[i][j]+(v[i]*v[j]+w[i]*w[j])/2))
assert H==[list(row) for row in transpose(H)]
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
P,r=eig(H)
P=[[x/sqrt(t) for x in row] for row,t in zip(P,r)]
Z=product(eig(congr(P,[list(map(float,row)) for row in M]))[0],P)
Z=[[F(round(x*10**14),10**14) for x in row] for row in Z]
h=congr(Z,H);m=congr(Z,M)
def off(a):return max(sum(abs(row[j]) for j in I if j!=i) for i,row in enumerate(a))
assert off(h)+max(abs(h[i][i]-1) for i in I)<F(1,10**11)
assert max(sum(map(abs,row)) for row in product(Z,U))<12
assert 8*F(7**71,fac(71))+4*3**7*(F(15**170,fac(170))+F(85,10**35)+F(5,10**39))+2*3**7*F(1,10**30)+F(71,10**22)+F(30*3**7,10**39)<F(1,10**19)
x,y=mv(Z,v),mv(Z,w)
assert max(map(abs,x+y))<2
D=[max(F(1,10**10),m[i][i]) for i in I]
assert max(D)<F(8,10)
assert off(m)+max(abs(m[i][i]-D[i]) for i in I)+n*F(1,10**15)<F(2,10**10)
def ceil(t):return F(int(t*10**18)+1,10**18)
score=sum(ceil((F(16,25)*(x[i]*y[j]-x[j]*y[i]))**2/(D[i]+D[j]-2*D[i]*D[j])) for i in I for j in range(i))
# add errors for exact signal and denominators
r=score*(1+F(2,10**5))+F(1,10**9)
ideal=r/(1+r/2)
print('relaxation and ideal ceiling billionths',int(score*10**9)+1,int(ideal*10**9)+1)
assert ideal<F(32096,10**6)
from math import isqrt
def root(t):return F(isqrt(int(t*10**32))+1,10**16)
B=product(Z,raw)
C=product(Z,U)
def end(j):
    return sum(sum((-1)**(i//2)*fac(i+j)*z[i]/(fac(j)*fac(i-j)) for i in range(j,len(z)) if i%2==k)**2 for k in [0,1] for z in C)
E=[isqrt(int(end(j)))+1 for j in range(n+6)]
W=2040
def tail(l):
    return sum(root(F(2*E[j]**2,3*(2*j+1-2*l)*W**(2*j+1-2*l))*(1+F(12*7*(2*j+1-2*l),36*W))) for j in range(3,len(E)))
curv=sum(8*(2*i+3)*(2*j+3)*(min(i,j)+1)*(min(i,j)+2)*(-1)**((i-j)//2)*a*b for z in B for i,a in enumerate(z) for j,b in enumerate(z) if (i-j)%2==0)
assert end(0)==end(1)==end(2)==0
assert root(curv)<13000
assert F(314,100)*2*11800/36-omega>W
assert F(314,100)/36-F(88,1000)**3/6>F(1,12)
assert (1+omega/W)**2+(F(245,16)/W)**2<F(102,100)
slack=F(13,10**6)
assert F(8,10)*F(102,100)*tail(1)**2/(F(147,8)*F(49,4))<slack*(1-F(1,10**11))
assert F(16,25)/((1-slack)*F(83,100))<F(8,10)
assert 2*F(147,8)*F(49,4)/(F(8,10)*(1-slack))<24**2
assert root(curv)*F(1001,1000)+2*omega*(24+omega*F(16,10))+F(16,10)*omega**2<15000
feedback=7*(F(480,9*W**3)+15000*root(F(400,21*W**7)))+F(3,10**9)
eps=F(142,100)*F(81,100)*tail(0)+feedback
assert F(8,10)*F(1001,1000)*(1+F(49,8)/W)<F(81,100)
k=1/(1-slack)
boost=ideal*k/(1-4*(k-1))
tv=2*root(F(16,10))*eps
finite=boost+6*tv
print('tails L2 and weighted, feedback and error in billionths',*[int(t*10**9)+1 for t in (tail(0),tail(1),feedback,eps)])
print('boosted ideal, finite ceiling billionths',int(boost*10**9)+1,int(finite*10**9)+1)
assert finite<F(34,1000)
assert F(4,5)*F(245,16)**2/(F(147,8)*F(49,4))>F(83,100)
assert F(1001,1000)**2*(1-F(1,10**11))*(1-slack)>1
assert 2/((1-slack)*F(83,100))<F(16,10)**2
assert F(8,10)*F(16,10)<F(14,10)
assert finite<F(32536,10**6)
assert F(319524,10**7)>F(98,100)*finite
