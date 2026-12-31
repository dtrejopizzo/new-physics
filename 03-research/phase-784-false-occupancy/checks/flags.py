from fractions import Fraction as F
from itertools import product
from math import comb
grid=[F(1,2**k) for k in (1,2,4,8,12)]
cases=0
for eta,d in product(grid,[F(0)]+grid):
    p=eta+(1-eta)*d
    l=eta/p
    t=eta*l
    assert (p-d)/(1-d)==eta
    for k in range(1,5):
        weight=sum(comb(4,j)*p**j*(1-p)**(4-j)*l**(2*k) for j in range(k,5))
        assert weight<=16*t**k
    for e,r in product([F(0)]+grid,[F(0),F(1)]+grid):
        w=1-l
        floor=(1-l*l*(1-e)**2)/2
        assert max(e,w)/2<=floor<=2*max(e,w)
        D=max(r*r,e,w)
        b=max(t**4,t**2*r**4/D if D else 0,t*r**6)
        assert t**3*r**2<=b<=t
        if l<=F(1,2):
            assert b<=2*max(t**4,t*r**6)
        if r:
            assert b==(t**4 if t*t*D>=r**4 else t**2*r**4/D if t>=r*r*D else t*r**6)
        cases+=1
print(cases,'posterior, calibration, and regime checks OK')
