from fractions import Fraction as F
from math import isqrt
def loss(L,r,a):
    h=F(1,isqrt(L))
    if not r:
        return h
    return max(min(h,h*h/(r*r)),min(a,a*a/(r*r)))
for j in range(2,12):
    t=F(1,2**j)
    y,z=2*t**5,t*t*(1-t**6)
    r=t*t*(1+t**6)
    a=2*y
    assert y*y+z*z==r*r and r<F(1,2)
    assert a<r*r
    for p in [6,8,10,12,14]:
        L=int(t**(-p))
        f=loss(L,r,a)
        scale=max(min(t**(p//2),t**(p-4)),t**6)
        assert scale/2<=f<=16*scale
print('50 bending checks')
for j in range(9):
    r=F(1,2**j)
    for i in range(13):
        a=r/2**i
        for k in range(13):
            L=4**k
            h=F(1,2**k)
            f=loss(L,r,a)
            raw=h+a+L*r*r/(1/h+L*a)**2
            corrected=(h*h+a*a)/(r*r)
            assert min(raw,corrected)<=3*f
print('1521 instrument comparisons')
