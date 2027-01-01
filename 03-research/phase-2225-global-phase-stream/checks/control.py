from fractions import Fraction as F
from math import comb
Q=10**22
def up(x):
    return F(-(-x*Q//1),Q)
def down(x):
    return F(x*Q//1,Q)
def power(x,n):
    a=F(1)
    while n:
        if n%2:a=up(a*x)
        x=up(x*x)
        n//=2
    return a
def expneg(x):
    t=a=F(1)
    for j in range(1,65):
        t=t*x/j
        a+=t
    return up(1/a)
N=100000
def check(m,h):
    L=4*m
    reject=2*expneg(F((m-h)**2,2*m))
    tau=F(899,900)
    k=4
    c=L//k
    u=F(9,10)
    v=[F(1,10)]+[F(0)]*(k-1)
    q=power(tau,c)
    q0=down(tau**c)
    g=down(F(999,1000)**(c-1))
    g1=up(g+F(1,Q))
    for _ in range(N//c):
        assert (1-q0)/10>=g/9000 and (1+9*q)/10>=g*F(999,1000)
        a=up(u*(9+q)/10+sum(v)*9*(1-q0)/10)
        b=up(u*((1-q0)/10-g/9000)+sum(v)*((1+9*q)/10-g*F(999,1000))+v[-1]*g1*F(999,1000)*reject)
        w=[up(x*g1*F(999,1000)) for x in v[:-1]]
        w[0]+=up(u*g1/9000)
        u,v=a,[b]+w
    v=sum(v)
    n=N//c-k+1
    rare=n*comb(L-1,7)*F(1,9000)**3*F(1,1000)**4
    wrong=6*n*expneg(F((h-4)**2,4*m))
    return [up(x) for x in (reject,u+v,rare,wrong,(u+v)/2+rare+wrong)]
def lower_power(x,n):
    a=F(1)
    while n:
        if n%2:a=down(a*x)
        x=down(x*x)
        n//=2
    return a
x=F(8999,9000)
control=down(F(9,20)*(2*lower_power(x,N//2-1)-power(x,N-1)))
values=check(128,99)
for name,v in zip(('bright reject','no acceptance','transition union','wrong directions','stream risk'),values):
    print(name,'upper in 1e-22 units',int(v*Q))
print('single-cut risk lower in 1e-22 units',int(control*Q))
assert values[-1]<F(135,100000) and control>F(346,100000)
assert control>F(5,2)*values[-1]
