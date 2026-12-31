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
for bins in (64,128):
    for v in (F(998,1000),F(999,1000),F(1)):
        for sigma in (F(3,100),F(5,100)):
            visibility=v*(1-sigma**2/2)
            c=visibility*(1-F(22,7)**2/(6*bins*bins))
            risk=F(120,2**16)
            for n in range(16):
                r=F(0)
                if n<12:
                    r=(lo(n*edge(n,n-1))+lo((n+1)*edge(n,n+1)))*lo(F(1,2))*c
                assert 0<=r<5
                risk+=(2*n+1-r*r)/2**(n+1)
            assert risk<F(25,64)
            noisy=risk+F(56,10000)+F(1,200)
            print(bins,v,sigma,'upper ppm',-int(-noisy*10**6//1))
            if bins==128 and v==F(999,1000) and sigma==F(3,100):
                assert noisy<F(3,8)
assert 2*F(5,8)*F(3,800)+F(3,800)**2<F(1,200)
