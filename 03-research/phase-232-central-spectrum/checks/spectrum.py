from fractions import Fraction as F
from math import isqrt
# Exact Gaussian rational arithmetic (real,imaginary).
def add(a,b): return a[0]+b[0],a[1]+b[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def star(a): return a[0],-a[1]
def plus(A,B): return [[add(x,y) for x,y in zip(r,s)] for r,s in zip(A,B)]
def adj(A): return [[star(x) for x in row] for row in zip(*A)]
def tr(A): return list(zip(*A))
def prod(A,B):
    from functools import reduce
    return [[reduce(add,(mul(x,y) for x,y in zip(r,s))) for s in zip(*B)] for r in A]
def triple(A,P,B): return tr(prod(prod(A,P),adj(B)))
def direct(k,x,z,t):
    p=F(1,4)+k*k
    m=F(1,2)-p
    l=k*z
    w=m+p*x
    B=[[(w,l),(0,0)],[(0,0),(w,-l)]]
    C=[[(m,0),(k,0)],[(k,0),(m,0)]]
    P=[[(F(1,2),0),(0,-t/2)],[(0,t/2),(F(1,2),0)]]
    Q=tr(P)
    A=plus(triple(adj(B),P,adj(B)),triple(C,Q,C))
    D=plus(triple(C,P,C),triple(B,Q,B))
    E=plus(triple(C,P,adj(B)),triple(B,Q,C))
    G=[list(a)+list(b) for a,b in zip(A+adj(E),E+D)]
    for j in (-1,1):
        # basis (|00>+j|11>, |01>+j|10>)/sqrt2
        H=[[add(G[i][h],mul((j,0),G[i][3-h])) for h in range(2)] for i in range(2)]
        assert all(G[3-i][3-h]==G[i][h] for i in range(4) for h in range(4))
        R=(w+j*k)**2+l*l
        assert add(H[0][0],H[1][1])==(R+m*m-2*j*l*m*t,0)
        assert add(mul(H[0][0],H[1][1]),mul((-1,0),mul(H[0][1],H[1][0])))==((R-m*m)**2*(1-t*t)/4,0)
def slope(b):
    K=4*b**4
    m=F(1,4)-K
    return -F(1,2)+K/(2*m)+2*K*K/(1-m)
lo,hi=416000000000,417000000000
while hi-lo>1:
    mid=(lo+hi)//2
    if slope(F(mid,10**12))>0: hi=mid
    else: lo=mid
assert slope(F(lo,10**12))<0<slope(F(hi,10**12))
print('local switch bracket in trillionths',lo,hi)
for b in (F(0),F(1,4),F(418,1000),F(1,2)):
    for u in (F(0),F(1,13),F(1,2),F(1)):
        for t in (F(-1),F(-1,3),F(0),F(7,100),F(1)):
            direct(2*b*b,(1-u*u)/(1+u*u),2*u/(1+u*u),t)
print('80 exact complex Gram checks passed')
def root(x):
    n=10**15
    return F(isqrt(x.numerator*n*n//x.denominator),n)
b=F(418,1000)
k=2*b*b
p=F(1,4)+k*k
m=1-p-F(1,2)
u=F(1,14)
x=(1-u*u)/(1+u*u)
l=k*2*u/(1+u*u)
t=F(7,100)
score=p+m*x
for j in (-1,1):
    R=(m+p*x+j*k)**2+l*l
    score+=root((R+m*m+abs(R-m*m)*root(1-t*t))/2-j*l*m*t)/2
assert score>1
print('achievable normalized score lower trillionths',int(score*10**12))
