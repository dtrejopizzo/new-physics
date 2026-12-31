"""Outward rational intervals for the two fixed readouts."""
from fractions import Fraction as Q
r,s=Q(141421,100000),Q(141422,100000)
u,v=Q(44721,100000),Q(44722,100000)
assert r*r<2<s*s and 5*u*u<1<5*v*v
for old in (True,False):
    if old:
        a,A=(2+r)/10,(2+s)/10
        b,B=(4+r)/40,(4+s)/40
        h,H=(a+4*b)/6,(A+4*B)/6
    else:
        a,A=(2+3*u)/10,(2+3*v)/10
        b,B=Q(1,10)+u/20,Q(1,10)+v/20
        h,H=(a-v/10+4*b)/6,(A-u/10+4*B)/6
    g,G=(a+b)/2,(A+B)/2
    c=g-(A-g)**2/(g-H)
    C=G-(a-G)**2/(G-h)
    assert 3*H/5<c<C<b<B<h<H<g
    assert (g-H)*(g-3*H/5)>(A-b)**2/4
    if old:
        assert (G-h)/(5*(a-H))<Q(95,1000)
        assert ((a-H)/(2*A-h-c))**2>Q(21,100)
    else:
        assert (g-H)/(5*(A-h))>Q(96,1000)
        assert v/100+6*H/35<b
print('Both square completions pass. Original below 0.095. Revised above 0.096.')
