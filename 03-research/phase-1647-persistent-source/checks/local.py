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
    return N,sum(x*x for x in one.values()),sum(x*x for x in same.values()),sum(x*x for x in cross.values())
for b in (4,8,20,40,50,80,100,125,160,200,250,400,500):
    N,a,d,f=counts(b)
    row=[b,N]
    for h in (F(32,3)/t**2,8/t**2):
        terms=3*a*h+ (6*d+F(9,4)*f)*h**2
        U=(3*c*(1+terms/N**2)+9*h**4/N)/(100000//b)
        w=V/(V+U)
        gain=w-w*w*U*(1/v-1/V)-64*eps/v
        row.extend([-(-U*10**9//1),gain*10**6//1])
    print(*row)
for b in range(4,13):
    rows=[(x,y) for x in combinations(range(b),2) for y in combinations(range(b),2) if x!=y and sum(x)==sum(y)]
    def square(items):
        return sum(a*a for a in Counter(items).values())
    assert counts(b)==(len(rows),square(i for x,y in rows for i in x),square(x for x,y in rows),square((i,j) for x,y in rows for i in x for j in y))
    for k in range(1,b//2+1):
        feasible=any(set(x).isdisjoint(y) and sum(x)==sum(y) for x in combinations(range(b),k) for y in combinations(range(b),k))
        assert feasible==(k>=2 and (k%2==0 or b>2*k))
print("direct overlap and character checks OK")
