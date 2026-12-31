from fractions import Fraction as F
from math import isqrt, factorial
N=40000
n=N//2
R=F(15,100)
e=F(98,100)
q=e*F(99,100)
l=F(47,100)
u=1-l
G=F(494,1000)
assert F(1,2)-u*u/50>G
S=F(1,2)+2*u*(1-e)/e+F(1,2)*F(6,100)**2
# E J^2 = .5+2p(1-e)/e+.5(1-2p)^2
def k(p): return 1+p*(1-e*p)/(e*(1-p)**2)
V=2*(4*k(l)-1)/q**2
root=lambda x:F(isqrt(x*10**24//1),10**12)
err=F(2,1)/(e*200*l*l*q)
assert 2*k(u)-1<F(7,2)
assert (root(F(4))+F(4,100)/(l*l))**2<5
def tail(x): return 1/sum(x**i/factorial(i) for i in range(60))
fail=2*tail(2*N*(e*F(2,100))**2)+tail(2*n*F(1,4)/121)
loss=105*(F(22,1)/q**2)**4/(N*R**2)**3+F(46,1)/q**2*fail
lower=(root(V)-err)**2-loss
print('additive lower floor',int(lower*1000))
for m in (800,1600,3200,4800):
    center=F(N,N-m)*2*(1+2*S/G**2)/q**2
    full=center*(1+R*R/3)+R**2/G**2*F(2*N,m)*(F(8,3)*S/q**2-G**2)
    print(m,'upper thousandths center and ball',int(center*1000)+1,int(full*1000)+1)
    assert center<lower
    if m==1600: assert center<lower*F(85,100)
