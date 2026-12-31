from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
def cubic(c):
    return 8*c**3+4*c*c-4*c-1
for x in (-901,-223,623):
    assert cubic(F(x,1000))*cubic(F(x+1,1000))<0
G=F(853,1000)
assert (4*G-2)**2<2
B=max(1/(G*F(623,1000))-F(1,3),1/(G*F(900,1000))+F(1,3))
D=F(2,7)*F(901-624,1000)
z0=F(16,25)*(F(4,7)+G*D/3)
C=F(2,7)*(F(624+901,1000))
p=F(314,100)
phase=F(1,10)
tau=F(1,100)
delay=F(1,10000)
N=50000
H=tau+phase**2+F(1,1000)
err=5*F(22,7)*delay+F(1,1000)
from itertools import product
tags=list(product(range(3),repeat=2))
def plus(a,b):return tuple((i+j)%3 for i,j in zip(a,b))
for s in tags:
    assert set(plus(a,s) for a in tags)==set(tags)
    for i in range(9):
        assert sum(int(a==tags[i]) for a in tags)==sum(int(plus(a,s)==tags[i]) for a in tags)==1
# Design rank modulo a prime gives a lower bound over the rationals.
rows=[]
for a,s in product(tags,repeat=2):
    b=plus(a,s)
    rows.append([int(v==k) for v in (a,b,s) for k in tags])
def rank(M):
    basis={}
    for row in M:
        t=row[:]
        for j in range(len(t)):
            if t[j]%101:
                if j in basis: t=[(x-t[j]*y)%101 for x,y in zip(t,basis[j])]
                else:
                    basis[j]=[x*pow(t[j],-1,101)%101 for x in t]
                    break
    return len(basis)
assert rank(rows)==25
print('81 assignments, rank 25, 56 residual dimensions')
for R in (64,96,128,192,256,384,512):
    L=R-1-delay
    lost=2*(1/L+5/(p*F(4,9)*L**2))/(F(4,9)*p*p)
    cov=F(1,100)*(F(4,7)+F(2,7)*F(278,1000))
    delta=C*H+err+lost+cov
    z=z0-delta
    n=16000
    assert N*z>n and (N*z-n)**2/(2*N*z)>12
    b=up(F(12))*((H-phase**2/2)*(1+F(1,64))*(1+delta/z)+B*(2*err+lost+cov)/z)+up(F(2,3))*delta/z
    risk=96*B*B/n+b*b+2/F(27,10)**12
    print(R,z*10**6//1,-(-risk*10**6//1))
    if R>=192: assert risk<F(1,8)
