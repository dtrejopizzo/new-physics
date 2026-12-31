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
def gram(price):
    E=[edge(i,j,k) for i,j in [(1,5),(5,1)] for k in range(3)]
    for i,j in product(range(6),repeat=2):
        expected=(base if i//3==j//3 else cross)[i%3][j%3]
        assert dot(E[i],E[j])==F(8,25)*expected
    rows=[]
    for a,x,y in product((0,4),W,range(256)):
        if tuple(((y>>k)&1)-((x>>k)&1) for k in (1,3,5,7)) not in [(-1,0,1,0),(1,0,-1,0)]:continue
        if tuple(bits(y&(5<<k))-bits(x&(5<<k)) for k in (0,4))!=((-1,0) if not a else (0,-1)):continue
        d=D(x,y,[a,a+2])
        if d:rows.append((x,d,a,ax(D(x,y,[a]),D(x,y,[a+2]),-1)))
    T=[[dot(d,e)+(price/W[x] if i==j else 0) for j,(_,e,_,_) in enumerate(rows)] for i,(x,d,_,_) in enumerate(rows)]
    B=[[dot(d,e) for _,e,_,_ in rows] for d in E]
    labels=mul(B,inv(T))
    def cost(t,u):
        s=[t if not a else u for x,d,a,k in rows]
        Z=[ax(d,k,m) for (x,d,a,k),m in zip(rows,s)]
        X=[]
        for e,lab in zip(E,labels):
            for c,z in zip(lab,Z):e=ax(e,z,-c)
            X.append(e)
        return [[(dot(x,y)+price*sum(c*f*(1+m*m)/W[row[0]] for c,f,m,row in zip(a,b,s,rows)))/F(8,25) for x,a in zip(X,labels)] for y,b in zip(X,labels)]
    return cost
def plus(A,B,s=1):return [[x+s*y for x,y in zip(a,b)] for a,b in zip(A,B)]
base=[[F(43,25),0,0],[0,F(199,150),0],[0,0,F(43,25)]]
cross=[[1,F(2,5),0],[F(2,5),F(9,50),0],[0,0,0]]
U=plus(base,cross)
def ax(d,e,t):
    d=dict(d)
    for k,v in e.items():add(d,k,t*v)
    return {k:v for k,v in d.items() if v}
f=gram(F(20,62))
from functools import lru_cache
@lru_cache(None)
def matrix(t,u):
    return f(t,u)
lam=F(16,100)
a0=F(41,20)
def ps(t):return (t/(1+t*t))**2
def cover(t,u,h):
    goal=lam-a0*(ps(max(0,abs(t)-h))+ps(max(0,abs(u)-h)))
    if goal<=0:return 1
    for i,j in product((-h,h),repeat=2):
        G=matrix(t+i,u+j)
        A=[[(U[i%3][j%3] if i//3==j//3 else 0)-v-goal*(i==j and i%3==2)
            for i,v in enumerate(row)] for j,row in enumerate(G)]
        try:inv(A)
        except AssertionError:
            assert h>F(1,512),(t,u,h)
            return sum(cover(t+x,u+y,h/2) for x,y in product((-h/2,h/2),repeat=2))
    return 1
print('boxes',cover(F(0),F(0),F(1)))
from fractions import Fraction as F
def solve(y,real):
    def cost(t):
        c,d,e,v,w=t
        b=1-c
        return ((c+e)**2+(b+d)**2)/2+2*((c-w/2)**2+(b-v/2)**2)+real*((d+e)**2/2+2*((d-w/2)**2+(e-v/2)**2)+2*(v+w)**2)+(1-y)/y*(F(43,25)*b*b+F(1,62)*(F(43,25)*c*c+F(68,25)*d*d+F(4,5)*d*v+F(113,75)*v*v)+F(68,25)*e*e+F(4,5)*e*w+F(113,75)*w*w)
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
def coeff(T,r):
    c,d,e,v,w=T
    b=1-c
    return (r*8*d*d-(1-r)*(2*d*d+2*v*v),
            r*8*e*e-(1-r)*(2*e*e+2*w*w),
            r*(4*d*e-8*(d*w+e*v)),
            r*(12*d*e+8*(d*w+e*v))-(1-r)*(4*d*e+4*v*w))
P=E=Q=L=M=S=0
for r in (0,1):
 T,C=solve(F(1,2),r)
 c,d,e,v,w=T;b=1-c;k=2*r;R=F(43,25)
 gap=F(5,2)*(c*c+b*b)+R*b*b+R*c*c/62-C
 A,B,H,J=coeff(T,r); den=(1+2*C)**2
 P+=(4*gap-10*c*c+max(0,A+abs(H)/2))/den
 Q+=(4*gap-10*b*b+max(0,B+abs(H)/2)+r*((2+12*R)*b*b-8*C*b))/den
 L+=(8*gap-20*c*b+max(0,J))/den
 M+=C/(1+2*C)
 E+=(R*b*b*(1+2*r)+F(68,25)*e*e+F(4,5)*e*w+F(113,75)*w*w)/den
 S+=b*b/den
 assert gap>0
 if r:R2=b*b/den
# Last axis is real. Bound the tilted cross term by Young's inequality.
D=4*R*abs(c*b)/den
extra=D**2/(4*62*F(3,50))
assert P+2*a0*S<0 and Q+F(3,50)<0 and L+4*lam*(2*S+3*R2)<0
assert E+extra<F(3,25)
assert M-lam*S<F(6912,10000)
assert F(6912,10000)+F(3,25)/40<F(25,36)
print('active mean < 6912/10000 + (3/25) mean squared secondary leakage')
# Scale the saving, retaining the same correction labels.
lam*=F(27,32)
a0*=F(27,32)
assert a0>=4*lam
E0=E-2*R*R2
O=E0-R*S
assert O>0 and E0>lam*S
upperP=P+a0*S*F(41,20)+4*O/5
upperQ=Q+2*R*R2+4*O/5
upperL=max(L+4*lam*(y*(S+3*R2)+S/y)+8*O*max(0,1-y) for y in (F(4,5),F(5,4)))
print('angular upper millionths',*[1+x*10**6//1 for x in (upperP,upperQ,upperL)])
assert max(upperP,upperQ,upperL)<0
cap=M-lam*S+(E0-lam*S)/40
print('active cap millionths',1+cap*10**6//1)
assert cap<F(69414,100000)<F(25,36)
# Eight-site orthogonal lifts. The secondary mixing matrix is a
# signed permutation of two orthogonal 2 by 2 blocks with common norm.
n=8
U=[[0]*4 for _ in range(4)]
for i in range(4):
    for j in range(4):
        if i//2==j//2:U[i][j]=-1 if i%2==j%2==1 else 1
assert all(sum(a*b for a,b in zip(r,s))==2*(i==j)
           for i,r in enumerate(U) for j,s in enumerate(U))
assert all(U[i][(i+2)%4]==0 for i in range(4))
assert n+n//2+4*(n//4)==2*(n+n//4)
print('eight-site orthogonality, disjoint edges and half budget OK')
# Exact triangle correction for two nonuniform complementary projectors.
for remove in (False,True):
    z=[F(1,3),F(2,3),F(2,3)]
    A=[[F(i==j)-a*b if remove else a*b for j,b in enumerate(z)] for i,a in enumerate(z)]
    x=[A[i][i] for i in range(3)]
    assert all(sum(A[i][k]*A[k][j] for k in range(3))==A[i][j] for i,j in product(range(3),repeat=2))
    charge=sum(A[i][j]*A[j][k]*A[k][i]/(x[i]*(1-x[j])) for i,j,k in product(range(3),repeat=3) if len({i,j,k})==3)/2
    assert sum(x)==F(3,2)-charge
    print('triangle rank and charge',sum(x),charge)
