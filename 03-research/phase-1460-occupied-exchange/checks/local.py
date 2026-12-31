from fractions import Fraction as Q
from math import comb,factorial
def tail(x):
    assert x>0
    return 1/sum(x**i/factorial(i) for i in range(50))
eps=Q(1,22000)
assert tail(Q(10))<eps
eta=Q(4,5)
for n in (2,3,4,6,8,12):
    R=2*eta**n/comb(2*n,n)
    F=R/2**(n-1)
    L=R*(1-eps)**n
    V=R*sum(comb(n,k)**2*eps**k for k in range(n+1))
    print(n,'F lower ppb',L**2*10**9//V,'ratio lower ppm',L**2*10**6//(V*F))
R=eta**2/3
F=R/2
L=R*(1-eps)**2
V=R*(1+4*eps+eps**2)
assert L**2/V>Q(1999,1000)*F
u=Q(3,25)
c=5*u*u/9
cut=Q(1,100)
tv=Q(1,1000)
noise=Q(11,10)*u*tv
null=u*u*F/(16*(u-c*Q(21,16)))+noise
alt=-u*(2*L-V)/16+c*Q(17,256)*V+noise
pol=2*tail(1000*(L-2*tv)**2/2)
for label,p in [('false positive',tail(98000*(u*cut-null))),('false negative',pol+tail(98000*(-u*cut-alt)))]:
    print(label,'ceiling ppb',-(-p*10**9//1))
    assert p<Q(1,100)
assert Q(1,148)**2>eps
assert 2*(1-eps)**2/(1+Q(1,148))**2>Q(197,100)
assert 2*eta**2/Q(6,1)==R
