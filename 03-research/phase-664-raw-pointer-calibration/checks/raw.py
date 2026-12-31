from fractions import Fraction as F
from itertools import product
for p in (F(1),F(19,20)):
    for f,e,j in product((F(0),F(1,200)),(F(19,20),F(1)),(-1,1)):
        if p==1 and f: continue
        l=F(24,25)*(e-f)
        a=b=c=d=F(0)
        for on,r,y in product((0,1),(-1,1),(0,1)):
            if not on and p==1: continue
            m=f+on*l*(1+r*j)/2
            prob=(p if on else 1-p)*(m if y else 1-m)/2
            w=1+(2*y-1)/p if on else 1-2*y/(1-p)
            s=r*(2*y-1)
            a+=prob*w
            b+=prob*w*w
            c+=prob*s
            d+=prob*s*w
        assert a==l and c==d==p*l*j and b<=F(12,5)
    g=F(1,5)*p*p
    V=15+3*F(1,16)*F(12,5)**2
    # Cross term may have either sign, use Cauchy bound below
    V+=2*F(1,16)*3
    risk=V/(4*g*g*833)
    assert risk<F(152,1000)
    print('active',p,'HS squared risk <=',risk)
