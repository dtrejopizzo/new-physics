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
        if d:rows.append((x,d))
    T=[[dot(d,e)+(price/W[x] if i==j else 0) for j,(_,e) in enumerate(rows)] for i,(x,d) in enumerate(rows)]
    B=[[dot(d,e) for _,e in rows] for d in E]
    L=mul(mul(B,inv(T)),list(zip(*B)))
    G=[[(dot(d,e)-L[i][j])/F(8,25) for j,e in enumerate(E)] for i,d in enumerate(E)]
    assert all(G[i][j]==G[(i+3)%6][(j+3)%6] for i,j in product(range(6),repeat=2))
    return [[v for v in row[:3]] for row in G[:3]],[row[3:] for row in G[:3]]
def plus(A,B,s=1):return [[x+s*y for x,y in zip(a,b)] for a,b in zip(A,B)]
base=[[F(43,25),0,0],[0,F(199,150),0],[0,0,F(43,25)]]
cross=[[1,F(2,5),0],[F(2,5),F(9,50),0],[0,0,0]]
def setup(price):
    G,K=gram(price)
    inv(plus(K,[[F(i==j,200) for j in range(3)] for i in range(3)]))
    K=plus(K,[[F(i==j,100) for j in range(3)] for i in range(3)])
    inv(K)
    return [[inv(plus(base,cross,s)),inv(plus(G,K,s))] for s in (1,1)]
def solve(x,y,odd,U):
    diag=[1,1,1,F(1,4),F(1,4),1,F(1,4),F(1,4),F(1,16)]
    n=5 if odd else 9
    A=[[F(diag[i]*(i==j)) for j in range(n)] for i in range(n)]
    for k,q in enumerate([x,y]):
        l,z,c=([F(0)]*9 for _ in range(3))
        l[1+k],l[5],l[7-k]=-1,-1,1
        z[8],z[6+k],z[3+k]=F(1,2),-F(1,2),-F(1,2)
        c[4-k],c[0],c[2-k]=1,-1,-1
        R=[v[:n] for v in [l,z,c]]
        T=mul(mul(list(zip(*R)),U[odd][k]),R)
        A=plus(A,T,q/(2*(1-q)))

    return inv(A)[0][0],inv.det
def poly(x,y,U):
    a,d=solve(x,y,0,U)
    b,e=solve(x,y,1,U)
    return (F(5,18)*(4-x-y)-(a+b)/2)*d*e*((1-x)*(1-y))**6
from math import comb
def inverse(n):
    A=[[F(comb(n,j)*i**j*(n+1-i)**(n-j),(n+1)**n) for j in range(n+1)]
       +[F(i==j) for j in range(n+1)] for i in range(n+1)]
    for i in range(n+1):
        A[i]=[u/A[i][i] for u in A[i]]
        for j in range(n+1):
            if i!=j:A[j]=[u-A[j][i]*v for u,v in zip(A[j],A[i])]
    return [r[n+1:] for r in A]
def cut(row,t):
    a,b=[],[]
    while row:
        a.append(row[0]);b.append(row[-1])
        row=[(1-t)*u+t*v for u,v in zip(row,row[1:])]
    return a,b[::-1]
def split(M,t):
    a,b=zip(*(cut(row,t) for row in M))
    return list(zip(*a)),list(zip(*b))
def check(M,d=6):
    if min(map(min,M))>=0:return 1
    if not d:return 0
    v=[check(b,d-1) for a in split(M,F(1,2)) for b in split(a,F(1,2))]
    return sum(v) if all(v) else 0

def certificate(lo,hi):
    U=setup(64*(1-lo)/lo)
    a=inverse(7)
    M=mul(mul(a,[[poly(lo+(hi-lo)*F(i,8),F(j,16),U) for j in range(8)] for i in range(8)]),list(zip(*a)))
    count=check(M)
    assert count
    for x,y in [(F(2,3),F(3,7)),(F(9,10),F(2,3))]:
        vec=lambda t:[comb(7,i)*t**i*(1-t)**(7-i) for i in range(8)]
        assert mul(mul([vec(x)],M),list(zip(vec(y))))[0][0]==poly(lo+(hi-lo)*x,y/2,U)
    print("flag range",lo,hi,"partner range 0 1/2 leaves",count)
for a,b in ((94,96),(96,98),(98,100)):
    certificate(F(a,100),F(b,100))
print("uncorrected edge Gram, reciprocal domination, off-grid checks OK")
