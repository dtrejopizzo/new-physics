from fractions import Fraction as F
from math import isqrt
Q=10**30
def lo(x):
    return F(x*Q//1,Q)
def hi(x):
    return -lo(-x)
def mat(fn):
    return [[fn(i,j) for j in range(2)] for i in range(2)]
def sub(A,B):
    return mat(lambda i,j:A[i][j]-B[i][j])
x=F(8999,9000)
y=F(999,1000)
tau=F(899,900)
p=F(1,10)
def step(n):
    return mat(lambda i,j:p+(i-p)*tau**n if j else 1-p-(i-p)*tau**n)
T=step(13)
Z=mat(lambda i,j:T[i][0]*x**287 if j==0 else F(0))
A=sub(step(300),Z)
# Nonnegative transfers for first and second nonempty blocks.
def paths(first,second,rounder=lo,n=333):
    mats=[[[rounder(e) for e in row] for row in M] for M in (Z,first,second)]
    assert all(e>=0 for M in mats for row in M for e in row)
    v=[[1-p,p],[0,0],[0,0]]
    for _ in range(n):
        v=[[rounder(sum(v[k][i]*mats[0][i][j]+(v[k-1][i]*mats[k][i][j] if k else 0) for i in range(2))) for j in range(2)] for k in range(3)]
    return list(map(sum,v))
zero,one,two=paths(A,A)
base=lo((zero+one)/2)
upper=hi(sum(paths(A,A,hi)[:2])/2)
assert upper-base<F(1,10**23)
print('outage floor interval units 1e-30',int(base*Q),int(upper*Q))
bonus=F(0)
mass=F(0)
rest=A
for k in range(1,10):
    M=287-k
    W=mat(lambda i,j:T[i][0]*M*x**(286-k)*y**(k-1)/9000000 if j==0 else F(0))
    rest=sub(rest,W)
    # The shorter weak run takes precedence, ties go to the first.
    prob=paths(W,mat(lambda i,j:rest[i][j]+W[i][j]))[2]+paths(rest,W)[2]
    mass+=prob
    chi=F(M*(2**k-1)+2*sum((M-j)*(2**(k-j)-1) for j in range(1,k)), M*M)
    root=F(isqrt(chi.numerator*Q**2//chi.denominator)+1,Q)
    assert root*root>=chi
    term=lo(prob*max(0,1-root)/2)
    bonus+=term
    print('length probability floor risk contribution floor',k,int(prob*Q),int(term*Q))
assert mass<=two
print('total lower units 1e-30',int((base+bonus)*Q))
# Full 144-cell halves, with an externally chosen grid.
P=mat(lambda i,j:T[i][1]*y**143*step(144)[1][j])
R=mat(lambda i,j:step(157)[i][1]*y**143 if j else F(0))
I=mat(lambda i,j:T[i][1]*y**287 if j else F(0))
good=mat(lambda i,j:P[i][j]+R[i][j]-I[i][j])
Z=sub(step(300),good)
miss=hi(sum(paths(good,good,hi)[:2])/2)
wrong=hi(666*(F(854,1000)**145+F(145,2**144)))
print('half miss, wrong, feasible upper units 1e-30',int(miss*Q),int(wrong*Q),int((miss+wrong)*Q))
assert (2*F(854,1000)-1)**2>F(1,2)
assert base+bonus>F(18929,10**9)>upper
assert miss+wrong<10*(base+bonus)
