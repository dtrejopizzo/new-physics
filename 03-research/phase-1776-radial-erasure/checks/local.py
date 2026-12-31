from fractions import Fraction as F
from math import factorial as fac,isqrt
def lo(x):
    return F(isqrt(int(x*10**24)),10**12)
def atan(q,k):
    return sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(k))
pi=16*atan(5,12)-4*atan(239,5)
assert pi>F(314159,100000)
def edge(n,m):
    if m<0:return 0
    k=(m+n+1)//2
    a=pi*F(fac(2*k),4**k*fac(k))**2/(fac(m)*fac(n))
    return a*F(2,m+n+2)**(m+n+2)*(m+1)**(m+1)*(n+1)**(n+1)
for bins in (16,32,64,128):
    risk=F(4*17+52,2**16)
    for n in range(16):
        r=0
        if n<12:
            r=(lo(n*edge(n,n-1))+lo((n+1)*edge(n,n+1)))*lo(F(1,2))*(1-F(22,7)**2/(6*bins*bins))
        assert 0<=r<5
        risk+=(2*n+1-r*r)/2**(n+1) if r else F(2*n+1,2**(n+1))
    noisy=risk+F(56,10000)+F(1,200)
    print(bins,'ideal and noisy upper ppm',*[ -int(-x*10**6//1) for x in (risk,noisy)])
assert noisy<F(3,8)
assert 2*F(5,8)*F(3,800)+F(3,800)**2<F(1,200)
assert 2*F(1,4000)**2*100<F(3,800)**2
assert (5*F(3,2)+3)*F(1,4000)<F(3,800)
