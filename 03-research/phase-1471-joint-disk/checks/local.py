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
assert check(charge,w)==F(7327,3)
H=a*a/4
n=100000
L=[]
for r,row in enumerate(charge):
    Q=(row[2]-2*H/2)/6
    B=Q+H/2
    assert B>=H and Q>0
    L.append((B,Q))
    print(r,B,Q)
B,Q=max(L)
upper=2*B/(n*H**2)
print('worst',L.index((B,Q)), 'upper', upper)
assert F(7324,3)/n<F(157,1000)**2
assert upper<F(34,1000)**2
t=F(1,3)
lower=4/(n*2*H**2/(B+Q-F(3,2)*t*H)+20/t**2)
assert lower>F(4,100)**2 and lower>F(7,5)*upper
print('passive lower',lower,'ratio lower',lower/upper)
print('asymptotic constants',2*B/H**2,2*(B+Q)/H**2)

