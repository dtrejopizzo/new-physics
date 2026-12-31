from fractions import Fraction as F
from math import isqrt
Q,d=509,255
pi=F(22,7)
n=[j*j%Q for j in range(d)]
assert all(len({(n[j+h]-n[j])%Q for j in range(d-h)})==d-h for h in range(1,d))
def sqbound(h):
    x=F(314*h,100*d)**2
    return min(1-x/6+x*x/120-x**3/5040+x**4/362880,F(100*d,314*h))**2
A=2*sum(sqbound(h) for h in range(1,d))
def up(x):
    return F(isqrt(x.numerator*10**18//x.denominator)+1,10**9)
def cap(m,v):
    assert 2*m-1 <= Q
    w2=F(2*m*m+1,3*m**3)
    lag=8*pi*F(m*m-1,3*m)
    risk=F(1,d)+up(Q*w2*A*(1-F(1,d)))/d+lag*(v+F(1,8*Q*32))
    return F(16,25)*risk+F(9,25*d)
for v in [F(1,600),F(1,550),F(1,500)]:
    x,m=min((cap(m,v),m) for m in range(1,256))
    print(v,m,int(x*10**6),'ppm floored')
assert cap(11,F(1,550)) < F(321893,10**6)
assert F(321893,10**6) < F(327108,10**6)
