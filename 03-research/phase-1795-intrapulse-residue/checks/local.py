from fractions import Fraction as F
from math import comb, factorial
M,d,K=160,8,39
N=(M-1)*d
a=[1]
for _ in range(d):
    b=[0]*(len(a)+M-1)
    for i,x in enumerate(a):
        for j in range(M):
            b[i+j]+=x
    a=b
def weights(j):
    return [(i,a[i]) for i in range(j,N+1,M)]
W=M**(d-1)
for j in range(M):
    assert sum(x for i,x in weights(j))==W
    assert sum((2*i-N)*x for i,x in weights(j))==0
    assert sum((2*i-N)**2*x for i,x in weights(j))*3==W*d*(M*M-1)
tv=tail=0
for l in range(K+1):
    def row(j):
        return [sum(x*comb(i,k)*comb(N-i,l-k) for i,x in weights(j)) for k in range(l+1)]
    u,v=row(0),row(M//2)
    assert sum(u)==sum(v)==W*comb(N,l)
    tv+=sum(abs(x-y) for x,y in zip(u,v))*99**(N-l)
    tail+=comb(N,l)*99**(N-l)
delta=F(tv,2*W*100**N)+1-F(tail,100**N)
p=F(22,7)**2
noise=(N*(p/3+F(5,8))/100+p*F(d*(M*M-1),3*40000))/(2*M*M)
err=1-(1-p/(2*M*M))*(F(9938,10000)-delta)+noise
mu=50000*(1-F(999,1000)*F(9995,10000)*F(999,1000)*(1-noise))
z=(251-mu)**2/(251+mu)
fail=1/sum(z**i/factorial(i) for i in range(24))
for name,x in [('tap',delta),('noise',noise),('error',err),('mean mistakes',mu),('reject',fail)]:
    print(name,'upper in billionths',-(-x*10**9//1))
assert mu<251 and err<F(1,100) and fail<F(1,100)
