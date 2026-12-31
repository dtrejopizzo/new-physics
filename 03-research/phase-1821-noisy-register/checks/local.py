from fractions import Fraction as F
from math import prod
M=66660
N=99990
B=404
n=1600
assert M%B==0 and M*3==N*2 and n//2+3*B<2048
def c(k):
    return prod(F(n-i,n+1+i) for i in range(k))
w=F(2,3)
d=F(1,16)
h=F(1,25)
p=F(1,10000)
var=F(n*n,4*(2*n-1))
delta=F(3,10000)
D=36*B*delta**2
e=max(2*p,D/2)
W=((1+c(12))/2-c(6)**2+D*((1-c(12))/2+D))/c(6)**2
gain=F(1,1000000)
op=(8*gain)**3/(6*(1-2*gain))
gate=4*M*(326+144*7)*op+4*(M//B)*F(1,10**10)
def q(t):
    return t**2/2
def g(t):
    return (1+w)*q(t)
def cert(lo,hi):
    assert M*q(lo)*h*h/(2*(1-q(lo)))>=24
    base=q(hi)+w*w*hi*(2-hi)/2
    extra=(B-1)*g(hi)**2*W+M*g(hi)**2*e**2-q(lo)*(1-w*w-2*(1+w)*e)
    upper=(base*(1+1/c(6)**2)+var/(9*B)+max(0,extra))/(M*((1-h)*g(lo))**2)+4*F(3,8)**24+gate
    lower=4/(N*(hi/(2-hi))**2/(1-3*d/2)+20/d**2)
    return upper,lower
pairs=[cert(F(i,10000),F(i+1,10000)) for i in range(7900,8100)]
print('upper ceil / lower floor in 1e-9',int(max(a for a,b in pairs)*10**9)+1,int(min(b for a,b in pairs)*10**9))
print('minimum improvement basis points',int(min(1-a/b for a,b in pairs)*10000))
print('blocks',M//B,'peak position',n//2+3*B,'pulses',M*(326*5+144*35))
assert all(10*a<9*b for a,b in pairs)
assert 6*B*delta<1
# weights on the two flag strata for eta=4/5
eta=F(4,5)
s2=F((B+1)*(2*B+1),6)
loss=F(11,24)*delta**2*s2*(36+w*16)/(1+w)
neg=B/(2*M*c(6)**2*g(eta)**2)
ratio=1+(1-q(eta))/(M*q(eta))
assert loss>neg
bad=(loss-neg)**2/ratio
sep=4/(N*(eta/(2-eta))**2)
assert bad>sep
print('unprotected floor / separate achievable ceil in 1e-9',int(bad*10**9),int(sep*10**9)+1)
assert (1+c(12))/2-c(6)**2 >= (1+c(8))/2-c(4)**2
assert 1-w*w-2*(1+w)*e>0
