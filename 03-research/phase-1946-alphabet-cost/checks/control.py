from fractions import Fraction as Q
from itertools import product
counts=[0,0]
for m,j,k,r in product(range(2,15),range(1,9),range(1,13),range(9)):
    delta=Q(j,8)
    h=1-delta/m
    e=Q(k,13)
    c=Q(1,m)+(1-Q(1,m))*Q(r,8)
    b=c-delta/m
    if b>=e:
        risk=e*c/b
    else:
        t=(1-e)/(1-b)
        assert t*b+1-t==e
        risk=t*c+1-t
    counts[int(b>=e)]+=1
    lower=e+delta/m*min(e/h,1-e)
    assert lower<=risk<=1 and lower<=min(1,e/h)
    if e<=Q(1,3):
        assert lower==e/h
assert all(counts)
for i,j in product(range(1,34),range(1,51)):
    e,eps=Q(i,100),Q(j,1000)
    x=1+e/eps
    m=-(-x.numerator//x.denominator)
    assert e/(m-1)<=eps
    if m>2:
        assert e/(m-2)>eps
print('mixed and single-label attacks',*counts)
print('1650 rounding tests; e=1/5, tolerance=1/100:',1+Q(1,5)/Q(1,100),'labels')
