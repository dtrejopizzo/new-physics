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
    if single:return [r[:3] for r in G[:3]]
    assert all(G[i][j]==G[(i+3)%6][(j+3)%6] for i,j in product(range(6),repeat=2))
    return [[v for v in row[:3]] for row in G[:3]],[row[3:] for row in G[:3]]
def plus(A,B,s=1):return [[x+s*y for x,y in zip(a,b)] for a,b in zip(A,B)]
base=[[F(43,25),0,0],[0,F(199,150),0],[0,0,F(43,25)]]
cross=[[1,F(2,5),0],[F(2,5),F(9,50),0],[0,0,0]]
G,K=gram(F(1,10000))
I=[[F(i==j,100) for i in range(3)] for j in range(3)]
inv(plus(K,I,F(1,2)))
M1=plus(plus(G,K),I)
M0=plus(base,cross)
inv(plus(M0,M1,-1))
from fractions import Fraction as F
def solve(y,real):
    def cost(t):
        c,d,e,v,w=t
        b=1-c
        return ((c+e)**2+(b+d)**2)/2+2*((c-w/2)**2+(b-v/2)**2)+real*((d+e)**2/2+2*((d-w/2)**2+(e-v/2)**2)+2*(v+w)**2)+(1-y)/y*mul(mul([[e,w,b]],price),[[e],[w],[b]])[0][0]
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
def primal(y,r):
    def quadratic(t):
        b,c,a,d,f,h=(t+[F(0)]*4)[:6]
        # c=c2, d=d1, h=d2, c1=h-a, e1=f-d, e2=b+c
        l,z,u=d-a-c,(f-h-b-c)/2,f-d-b-h+a
        D,V,K=F(68,25),F(113,75),F(2,5)
        return (b*b+c*c+(h-a)**2+a*a+((f-d)**2+(b+c)**2+d*d+h*h)/4+f*f/16+
                y/(2*(1-y))*mul(mul([[l,z,u]],inv(price)),[[l],[z],[u]])[0][0])
    n=6 if r else 2
    U=[[F(i==j) for i in range(n)] for j in range(n)]
    M=[[(quadratic([a+b for a,b in zip(i,j)])-quadratic(i)-quadratic(j))/2 for j in U]+[i[0]] for i in U]
    for i in range(n):
        assert M[i][i]>0
        M[i]=[x/M[i][i] for x in M[i]]
        for j in range(n):
            if j!=i:M[j]=[x-M[j][i]*z for x,z in zip(M[j],M[i])]
    return M[0][-1]

MF=gram(F(1,10000),True)
price=plus(M1,I,4)
inv(plus(price,MF,-1))
y=F(4,9)
inv(price)
print('partner and flag Loewner tests passed')
val=0
for i in (0,1):
    T,C=solve(y,i)
    assert primal(y,i)==2*C/(1+2*C)
    val+=C/(1+2*C)
assert val<F(69366,100000)<F(25,36)
print('primal and dual agree, active upper millionths',1+val*10**6//1)
assert F(4,5)*F(69366,100000)<F(5,9)
