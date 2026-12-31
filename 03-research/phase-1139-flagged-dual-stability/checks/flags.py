from math import isqrt
from fractions import Fraction as Q
p=Q(1,4)
for d in (4,16,64,256):
    k=isqrt(d)
    f=Q(1,d**3)
    t=1-p*(1+f)
    ell=p*(1+f)**2+(d-k)*f*t
    assert ell+k*f*t==p*(1+f)**2+d*f*t
    for sign in (-1,1):
        a=1+2*f
        b=1+f
        w=sign*f/2
        u,v=1-p*a,1-p*b
        det=u*v-p*p*w*w
        assert det>0
        for x,y in ((1,2),(3,-1),(0,1)):
            z=(v*x+p*w*y)/det
            r=(p*w*x+u*y)/det
            assert u*z-p*w*r==x and v*r-p*w*z==y
            assert det*(x*z+y*r)==v*x*x+u*y*y+2*p*w*x*y
    print(d,k,ell)
