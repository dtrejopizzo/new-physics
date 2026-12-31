from fractions import Fraction as F
from itertools import product
def bits(x):return bin(x).count('1')
def act(x,i,create=False):
    if (x>>i)&1==create:return x,0
    return x^(1<<i),(-1)**bits(x%(1<<i))
W={a+16*b:F(2**(bits(a)+bits(b)+(bits(a)==2)+(bits(b)==2)),625)
   for a,b in product([0,1,2,4,8,3,12],repeat=2)}
assert sum(W.values())==1
def key(a,b):return min(a,b),max(a,b)
def add(d,k,v):
    if v:d[k]=d.get(k,0)+v
def D(x,y,indices):
    d={}
    for i in indices:
        z,t=act(x,i)
        add(d,key(y,z),t)
        z,t=act(y,i,True)
        add(d,key(z,x),-t)
    return d
def dot(d,e):
    return sum((v*e.get((x,y),0)/(W.get(x,0)+W.get(y,0)) for (x,y),v in d.items()),F(0))
def edge(i,j,k):
    d={}
    for x,p in W.items():
        z,t=act(x,i)
        if not t:continue
        a=i//4*4
        if (bits(x&(15<<a))==1)!=(k==1):continue
        if k==2:z^=5<<a
        for h,b in D(x,z,[j]).items():add(d,h,p*t*b*(2 if k==1 else 1))
    return d
def inv(A):
    n=len(A)
    M=[list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    det=F(1)
    for i in range(n):
        det*=M[i][i]
        assert M[i][i]>0
        M[i]=[F(x)/M[i][i] for x in M[i]]
        for j in range(n):
            if i!=j:M[j]=[x-M[j][i]*y for x,y in zip(M[j],M[i])]
    inv.det=det
    return [r[n:] for r in M]
def mul(A,B):
    return [[sum(u*v for u,v in zip(row,col)) for col in zip(*B)] for row in A]
def gram(price,single=False):
    E=[edge(i,j,k) for i,j in [(1,5),(5,1)] for k in range(3)]
    for i,j in product(range(6),repeat=2):
        expected=(base if i//3==j//3 else cross)[i%3][j%3]
        assert dot(E[i],E[j])==F(8,25)*expected
    rows=[]
    for a,x,y in product((0,) if single else (0,4),W,range(256)):
        if tuple(((y>>k)&1)-((x>>k)&1) for k in (1,3,5,7)) not in [(-1,0,1,0),(1,0,-1,0)]:continue
        if tuple(bits(y&(5<<k))-bits(x&(5<<k)) for k in (0,4))!=((-1,0) if not a else (0,-1)):continue
        d=D(x,y,[a,a+2])
        if d:rows.append((x,d))
    T=[[dot(d,e)+(price/W[x] if i==j else 0) for j,(_,e) in enumerate(rows)] for i,(x,d) in enumerate(rows)]
    B=[[dot(d,e) for _,e in rows] for d in E]
    L=mul(mul(B,inv(T)),list(zip(*B)))
    G=[[(dot(d,e)-L[i][j])/F(8,25) for j,e in enumerate(E)] for i,d in enumerate(E)]
    if single:return G
    assert all(G[i][j]==G[(i+3)%6][(j+3)%6] for i,j in product(range(6),repeat=2))
    return [[v for v in row[:3]] for row in G[:3]],[row[3:] for row in G[:3]]
def plus(A,B,s=1):return [[x+s*y for x,y in zip(a,b)] for a,b in zip(A,B)]
base=[[F(43,25),0,0],[0,F(199,150),0],[0,0,F(43,25)]]
cross=[[1,F(2,5),0],[F(2,5),F(9,50),0],[0,0,0]]
def solve(y,real):
    def cost(t):
        c,d,e,v,w=t
        b=1-c
        return ((c+e)**2+(b+d)**2)/2+2*((c-w/2)**2+(b-v/2)**2)+real*((d+e)**2/2+2*((d-w/2)**2+(e-v/2)**2)+2*(v+w)**2)+X*mul(mul([[d,v,c]],primary),[[d],[v],[c]])[0][0]+(1-y)/y*mul(mul([[e,w,b]],price),[[e],[w],[b]])[0][0]
    z=[F(0)]*5
    u=[[F(i==j) for j in range(5)] for i in range(5)]
    M=[[(cost([a+b for a,b in zip(x,y)])-cost(x)-cost(y)+cost(z))/2 for y in u]+[(cost([-a for a in x])-cost(x))/4] for x in u]
    for i in range(5):
        assert M[i][i]>0
        M[i]=[a/M[i][i] for a in M[i]]
        for j in range(5):
            if i!=j:M[j]=[a-M[j][i]*b for a,b in zip(M[j],M[i])]
    t=[r[-1] for r in M]
    c,d,e,v,w=t
    return t,cost(t)

I=[[F(i==j) for j in range(3)] for i in range(3)]
M0=plus(base,cross)
X=F(1,35000)
G,K=gram(2000*X)
B=gram(2000*X,True)
primary=plus(M0,I,F(1,1000))
price=plus(plus(G,K),I,F(29,1000))
def diag(A,B):
    return [r+[0]*3 for r in A]+[[0]*3+r for r in B]
def certify(T):
    assert all(T[i][j]==T[j][i] for i,j in product(range(len(T)),repeat=2))
    inv(T)
certify(primary)
certify(price)
certify(plus(diag(price,primary),B,-1))
certify(plus(price,plus(G,K,-1),-1))
certify(plus(price,plus(G,K),-1))
certify(plus(primary,plus(base,cross,-1),-1))
print('all three reciprocal comparisons OK')
y=F(4,9)
val=sum(C/(1+2*C) for _,C in (solve(y,i) for i in (0,1)))
assert val<F(69333,100000)<F(25,36)
print('active upper millionths',1+val*10**6//1)
assert 36+16+2+4*9==2*45
assert 1/(1+X)>y>F(2,36)>X/(1+X)>0
print('36 full sites, nine omitted, rank 90')
Q=E=0
coef=[0]*5
for r in (0,1):
    (c,d,e,v,w),C=solve(y,r)
    b=1-c
    R=price[2][2]*F(5,4)
    gap=F(5,2)*(c*c+b*b)+X*primary[2][2]*c*c+R*b*b-C
    k=r*(4*C/b-4*R)/(1+2*R)
    M=r*8*e*e-(1-r)*2*(e*e+w*w)
    J=r*(12*d*e+8*(d*w+e*v))-(1-r)*(4*d*e+4*v*w)
    Q+=(4*gap-10*b*b+max(0,M)+(k*k/2+(4*k+k*k)*R)*b*b-4*k*C*b)/(1+2*C)**2
    D=plus(primary,price,-1)
    m=mul(mul([[e,w,0]],D),[[e],[w],[0]])[0][0]
    coef=[x+v0/(1+2*C)**2 for x,v0 in zip(coef,[2*gap-5*c*b+F(5,4)*D[2][2]*b*b,-gap,J/4+F(5,4)*m,F(5,4)*D[2][2]*b*b*k*k,M])]
    assert k>=0
    E+=20*(e*e+w*w+b*b*(1+k/2)**2)/(1+2*C)**2
    # Rational unit v=(t,A,-t,B) in the physical branches
    for t,A,B0 in [(F(1,2),F(1,2),F(1,2)),(F(2,5),F(4,5),F(1,5)),(F(2,3),F(1,3),F(0))]:
        assert 2*t*t+A*A+B0*B0==1
        f=2*t*t
        q=t*t+A*A-F(1,2)
        s=2*A*B0
        assert s*s==(1-f)**2-4*q*q
        def cost(z,T):return mul(mul([z],T),[[j] for j in z])[0][0]
        def pair(a,b0,T):
            return cost([s*e*a,s*w*a,b*b0*(1-k*q)],T)+cost([s*e*b0,s*w*b0,b*a*(1+k*q)],T)
        rhs=s*s*cost([e,w,b],price)+price[2][2]*b*b*(1+(4*k+k*k)*q*q-s*s)
        rhs+=f*(s*s*m+D[2][2]*b*b*(1+k*k*q*q))
        assert pair(A,B0,price)+pair(t,-t,primary)==rhs
a0,a1,a2,a3,_=coef
h=F(12,1000)
assert a2<=-h and a1+2*h<0
assert a0-h+E/99<-F(5,1000)
assert Q+max(0,a3+4*h)<-F(2,100)
assert 20*(1+99)*X==F(20,350)
print('six overlap identities, f penalty > .005, q squared penalty > .02')
