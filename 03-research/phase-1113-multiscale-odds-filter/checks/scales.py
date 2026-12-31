from fractions import Fraction as F
from itertools import product
values=[F(1,2**k) for k in (1,2,10,100,1000)]
a=min(values)
for x,y in product(values,repeat=2):
    z=2*a/(x+y)
    assert (x+y)*z==2*a and x*z==2*a*x/(x+y)
    for v in (F(1,3),F(1,2),F(2,3)):
        assert (v<=x/(x+y))==(x>=v*y/(1-v))
for h,b in product(values,repeat=2):
    p=F(1,4)
    off=h*b/4
    c=1-p*(1+h)
    d=1-p*(1+b)
    det=c*d-p*p*off**2
    assert det>0 and -p*off*c+c*p*off==0
print('25 extreme-scale pairs, 75 masks and 25 adjugate checks passed')
