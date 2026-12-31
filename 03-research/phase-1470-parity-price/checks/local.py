from fractions import Fraction as F
from itertools import product
from math import comb,prod
W=list(product(range(2),repeat=4))
R=range(5)
a=F(2,5)
def P(x,y):
    return prod(a*(s+i) if j else 1-a*(s+i)
                for s,i,j in zip((1,1,0,0),x,y))
rows=[[sum(P(x,y) for x in W if sum(x)==r)/comb(4,r) for y in W] for r in R]
def solve(M,b):
    M=[row+[t] for row,t in zip(M,b)]
    for i in R:
        M[i]=[x/M[i][i] for x in M[i]]
        for j in R:
            if i!=j:M[j]=[x-M[j][i]*y for x,y in zip(M[j],M[i])]
    return [row[-1] for row in M]
def dot(u,v):return sum(i*j for i,j in zip(u,v))
par=[(-1)**r for r in R]
def check(A,w):
    C=list(zip(*A))
    q=[dot(w,u) for u in C]
    G=[[sum(u[i]*u[j]/b for u,b in zip(C,q)) for j in R] for i in R]
    h=solve(G,par)
    g=[dot(h,u)/b for u,b in zip(C,q)]
    assert [dot(row,g) for row in A]==par
    moments=[dot(row,[v*v for v in g]) for row in A]
    print('ceilings',[-(-v//1) for v in moments])
    assert max(moments)==moments[-1]==dot(h,par)
    assert max(moments[:-1])+4<moments[-1]
    print("second moment",moments[-1])
    return dot(h,par)
charge=[[sum(t for t,y in zip(row,W) if sum(y)==k) for k in R] for row in rows]
w=[0,0,0,0,1]
assert check(charge,w)<2443 and check(rows,w)<1198
assert F(1198,100000)<F(11,100)**2
assert F(2443,100000)<F(157,1000)**2
for A in (rows,charge):
    Q=list(zip(*A))
    q=[dot(u,[F(comb(4,i),16) for i in R]) for u in Q]
    D=[dot(u,[F(comb(4,i)*par[i],16) for i in R]) for u in Q]
    I=sum(d*d/t for d,t in zip(D,q))
    s=max(abs(d/t) for d,t in zip(D,q))
    print('information',I,'max score',s)
    # symmetric prior average
    b=F(4,5)
    risk=1/(100000*I/(1-b*b*s*s)+10/b**2)
    assert risk>(F(71 if A==rows else 98,1000))**2
    print('risk scaled by million',int(10**6*risk))

