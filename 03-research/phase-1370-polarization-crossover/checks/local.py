from fractions import Fraction as F
from math import comb
def spin_loss(b,r):
    p=(1+r)/2
    q=1-p
    mass=loss=F(0)
    for l in range(b//2+1):
        mult=comb(b,l)-(comb(b,l-1) if l else 0)
        w=[mult*p**(b-l-j)*q**(l+j) for j in range(b-2*l+1)]
        z=sum(w)
        mass+=z
        loss+=sum(j*j*x for j,x in enumerate(w))-sum(j*x for j,x in enumerate(w))**2/z
    assert mass==1
    return 4*loss/(b*(1-r*r))
for b in range(1,41):
    assert (1+F(1,b))**b<4
    for r in map(F,['0','1/16','1/4','1/2']):
        g2=1-r*r
        s2=F(1,b+1)
        c2=1-s2
        B2=b*4*(c2*r*r+s2*g2+s2)/g2+b*(b-1)*4*r*r*s2/g2
        assert B2<=12*(1+b*r*r)
        loss=spin_loss(b,r)
        assert loss<=1 and loss*b*r*r<=1
        if b==40:print('depth',b,'r',r,'spin longitudinal loss ppm floor',int(loss*10**6))
print('checked 160 block laws')
