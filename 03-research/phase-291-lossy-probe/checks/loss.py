from fractions import Fraction as F
from itertools import product
from math import prod
# All diagonal coefficients of the support certificate.
for r in product((F(5,4),F(2),F(5)),repeat=3):
    x,y,z=r
    eps=y*(x-1)*(z-1)/2
    for h in (0,1):
        face=[]
        for i,j,k in product(range(2),repeat=3):
            f=x**i*y**j*z**k
            plane=(x+(x+1)*(i-1)-j-k if h else
                   y-eps+(y*(x-1)+eps)*i+(y*(z-1)+eps)*k+(prod(r)+1)*(j-1))
            assert f>=plane
            if f==plane:face.append((i,j,k))
        assert set(face)==({(1,0,0)} if h else {(1,1,0),(0,1,1)})
print('27 attenuation triples, 432 diagonal inequalities, exact faces OK')
for d,s in product((F(1,5),F(1,2),F(4,5)),repeat=2):
    t=1-s
    assert (1-d*s)*(1-d*t)-(1-d)==d*d*s*t
    assert -d*t*(1-d*s)+d*t==d*d*s*t
print('9 splitter/detector pairs, both inversions OK')
