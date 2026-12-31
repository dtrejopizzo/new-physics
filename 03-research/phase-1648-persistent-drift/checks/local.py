from fractions import Fraction as F
from math import factorial
n=25000
t=F(19,20)
g=F(726,3125)
r=(F(1,9*134**9)+F(1,2**80))*19/1249
defect=F(7,3)**9/sum(F(20**i,factorial(i)) for i in range(61))
print("defect upper ppb",-(-defect*10**9//1))
c=F(16,100)
s=c/20
alpha=c+7*s
C=15+(F(9,4)*c*c+F(73,4)*s*s)/(1-alpha**2)-g*(1-alpha)**2/(1+alpha)
V=15*s*s
v=V*(1-defect)
eps=16*n*r
from collections import Counter
from itertools import combinations
def counts(b):
    groups=Counter(i+j for i,j in combinations(range(b),2))
    N=sum(k*(k-1) for k in groups.values())
    # ordered oriented rows. count occurrences of one ket, both ket, and ket-bra
    one=Counter()
    same=Counter()
    cross=Counter()
    for i,j in combinations(range(b),2):
        a=groups[i+j]-1
        one[i]+=a
        one[j]+=a
        same[i,j]=a
    for i in range(b):
        for j in range(b):
            if i==j: continue
            # i+k=j+l, k excludes i,j and l excludes i,j
            lo=max(0,j-i)
            hi=min(b,b+j-i)
            cross[i,j]=hi-lo-sum(lo<=k<hi for k in {i,j,2*j-i})
    assert sum(one.values())==2*N and sum(cross.values())==4*N
    return N,max(one.values()),max(same.values()),max(cross.values())
for b in (80,100,125,160,200,250):
    N,a,d,f=counts(b)
    for j in (75,80,85,90,95):
        l=F(j,100)
        q=(t-l)/(t+l)
        angle=F((b-1)**2,4*50000)+F(4,100)
        rho=(1-q*q)**4*(1-angle**2/2)
        assert rho>F(1,2)
        row=[b,j,rho*10**6//1]
        for h in (F(32,3),F(8)):
            H=h*(1+q*q)/t**2
            terms=6*a*H+(6*d+9*f)*H**2
            U=(3*c*(1+terms/N)+9*H**4/N)/(100000//b)
            D=V+3*c*c*((1-rho)/2)**2+U
            w=rho*v/D
            gain=(l/t)**8*w*rho*v/V-64*eps/v
            row.extend([w*10**6//1,gain*10**6//1])
        print(*row)
for b in range(4,14):
    pairs=list(combinations(range(b),2))
    rows=[(x,y) for x in pairs for y in pairs if x!=y and sum(x)==sum(y)]
    assert counts(b)==(len(rows),max(Counter(i for x,y in rows for i in x).values()),max(Counter(x for x,y in rows).values()),max(Counter((i,j) for x,y in rows for i in x for j in y).values()))
    Z={x:(x[0]-3)*(x[1]+1) for x in pairs}
    direct=sum(Z[x]*Z[y] for x,y in rows)
    bins=Counter()
    for x in pairs: bins[sum(x)]+=Z[x]
    assert direct==sum(z*z for z in bins.values())-sum(z*z for z in Z.values())
print("incidence and pooling checks OK")
