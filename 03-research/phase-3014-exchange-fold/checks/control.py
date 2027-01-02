from fractions import Fraction as F
from math import isqrt
def upper(k):
    a=isqrt(k*10**8)
    return F(a+1,10000)
def price(m):
    return sum(4*(upper(min(t,m-t))+2)**2 for t in range(2,m+1))
B=price(500)
assert all(min(t,m-t)<=min(t,500-t) for m in range(2,501) for t in range(2,m+1))
print("fold coefficient below",B//1+1)
base=F(1441,10**6)-(F(22,7)/502)**2
R=F(164060204,10**12)
for c,r,f in [(1000,15,0),(20,20,40)]:
    x=base+R+2*(499*c+B*r+511**2*f)/10**12
    print("common, differential, final in 1e-12 units",c,r,f,"upper risk / 1e-12",x*10**12//1+1)
    assert x<F(1604,10**6)
