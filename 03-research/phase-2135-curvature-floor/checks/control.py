from fractions import Fraction as F
from math import isqrt,factorial,prod
from itertools import product
D=10**38
def cell(i,n,A,b):
    a=F(i,n)
    c=F(i+1,n)
    u=(a+c)/2
    t2=(a*a+a*c+c*c)/3
    t4=sum(a**j*c**(4-j) for j in range(5))/5
    rows=[
        (A,[0,0,1,0,0,-u]),
        (F(2,t2),[0,0,1,0,0,0]),
        (1,[-n,0,0,n,0,0]),
        (6*b/t4,[-a*n,0,-2,c*n,0,0]),
        (b,[0,-n,0,0,n,0]),
        (3*b,[2*n*n,n,0,-2*n*n,n,0]),
        (5*b,[-6*n*n,-n,12*n*n,-6*n*n,n,0])]
    return [[int(D*sum(w*r[j]*r[k] for w,r in rows)) for k in range(6)] for j in range(6)]
def bound(cells,weights):
    n=len(cells)
    carry=[[0]*3 for _ in range(3)]
    history=[]
    for step,(M,w) in enumerate(zip(cells,weights)):
        G=[[w*(M[j][k]-6*(j==k)) for k in range(6)] for j in range(6)]
        for j,a in enumerate((0,1,5)):
            for k,c in enumerate((0,1,5)):G[a][c]+=carry[j][k]
        if not step:
            for k in range(6):G[k][0]=G[0][k]=0
            G[0][0]=D
        rec=[]
        for j in range(5 if step==n-1 else 3):
            p=G[j][j]
            assert p>0
            rec.append(G[j])
            for l in range(j+1,6):
                for k in range(j+1,6):
                    G[l][k]-=G[l][j]*G[j][k]//p+6*(l==k)
        carry=[r[3:] for r in G[3:]]
        history.append(rec)
    value=F(G[5][5],D*sum(weights))
    x=[D]
    costs=[]
    for M,rec in reversed(list(zip(cells,history))):
        for row in reversed(rec):x.insert(0,-sum(v*y for v,y in zip(row[-len(x):],x))//row[len(row)-len(x)-1])
        costs.append(sum(x[i]*M[i][j]*x[j] for i,j in product(range(6),repeat=2))//(D*D))
        x=x[:2]+[D]
    return value,costs[::-1]
def find(A,b,n,steps):
    cells=[cell(i,n,A,b) for i in range(n)]
    weights=[(2*i+1)**2*(4*n*n-(2*i+1)**2)**2 for i in range(n)]
    best=0
    for j in range(steps):
        value,costs=bound(cells,weights)
        if value>best:best=value; prior=weights
        weights=[max(1,w*(D+max(-D//2,min(D,2*(q-int(value*D)))))*10**12//(D*sum(weights))) for w,q in zip(weights,costs)]

    return best,prior

# RE2134 upper brackets for A=F R^2, rounded outward again.
B,m=83,1200
N=B*m
X=F(isqrt(10**60//100000),10**30)
Xu=X+F(1,10**30)
eps=F(1,50000)
assert Xu<F(57,1000)**2
# Check the coefficient convention against direct occupancy enumeration.
for n in range(1,6):
    for l in range(1,5):
        f,h=F(2,5),F(7,10)
        poly=[1,f]+[(n*h)**j/factorial(j) for j in range(2,n+1)]
        for k in range(min(5,l*n)+1):
            val=sum(prod(poly[q] for q in a) for a in product(range(n+1),repeat=l) if sum(a)==k)
            if k==2:assert 4*val==2*l*(l-1)*f*f+(2*l*n*n*h*h if n>=2 else 0)
            if k==1:assert val==l*f
for i,A in enumerate((F(497846,10000),F(574224,10000))):
    assert A>F([49784581489,57422383166][i],10**9)
    beta=1/(2*A*(F(B-1,B)+F(1,B)*N*Xu/A/F(943,1000)))
    q,w=find(A,beta,192,180)
    assert min(w)>0 and len(w)==192
    assert q==bound([cell(j,192,A,beta) for j in range(192)],w)[0]
    old=F([164356013,144712526][i],10**12)
    lo=q*X/A
    floor=(1-eps)*lo+eps*X*(1-F(4,10**8))
    base=F([193099598,168686741][i],10**12)
    assert old<lo<floor<base
    print('setting',i,'beta millionths lower',int(beta*10**6),'q billionths lower',int(q*10**9))
    print('nominal floor, excess over first-order witness, robust floor in trillionths',int(lo*10**12),int((lo-old)*10**12),int(floor*10**12))
    print('relative ceiling basis points',int(10000*(1-floor/base))+1)
