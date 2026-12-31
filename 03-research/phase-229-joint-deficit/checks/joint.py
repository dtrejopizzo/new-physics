from fractions import Fraction as F
from math import isqrt

scale=10**30
def root(n):
    k=isqrt(n*scale**2)
    assert k*k<n*scale**2<(k+1)**2
    return F(k,scale),F(k+1,scale)

l,u=root(5)
gl,gu=(l-1)/2,(u-1)/2
l,u=root(6)
rl,ru=5-2*u,5-2*l
l,u=root(2)
# m/k = 1/(4k)-k, maximal in entangled regime at k=(3-2sqrt(2))/2.
kmin=(3-2*u)/2
slope=gu/4+2*ru/(1+ru)
assert (1/(4*kmin)-kmin)*slope<1
assert gl>0 and rl>0
def gap(b,price):
    k=2*b*b
    p=F(1,4)+k*k
    return 3*k-p-(F(1,2)-p)*price
lo,hi=220000000000,224000000000
pl,pu=gl**2/8+rl,gu**2/8+ru
while hi-lo>1:
    mid=(hi+lo)//2
    if gap(F(mid,10**12),pl)<0:
        lo=mid
    else:
        hi=mid
assert gap(F(lo,10**12),pl)<0<gap(F(hi,10**12),pu)
print('sufficient exclusion endpoint in trillionths',lo,hi)
print('joint price lower millionths',int(pl*10**6))
print('maximal slope charge upper millionths',int((1/(4*kmin)-kmin)*slope*10**6)+1)
