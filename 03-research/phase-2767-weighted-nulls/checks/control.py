from fractions import Fraction as F
from itertools import product
from math import factorial
q=F(6,25)
for j in range(4):
    p=[1-3*q if i==j else q for i in range(4)]
    best=max(sum(p[2*x+y]*(-1)**(x*y)*t[x]*t[2+y] for x,y in product(range(2),repeat=2)) for t in product((-1,0,1),repeat=4))
    assert best==1-2*q
    f=sum(v*v for v in p)
    d=p[0]*p[3]+p[1]*p[2]
    z=F(4,25)
    assert z>f/2 and z*z-f*z+d*d>0
assert sum(F(36,5)**i/factorial(i) for i in range(32))>F(4000,3)
print('324 local tables across four laws, Gaussian < 2/5, tail < 3/4000')
