from fractions import Fraction as F
from itertools import product
c,p,a=F(1,8),F(1,4),F(3,4)
b=2*c/3
A,B=8*c*c*p*p/9,3*b*b*p*(1-a*p)
z0=A/(2*B)
assert z0==F(4,39) and A==4*p*p*c*b/3
vs=[(i,j,i*j,1) for i,j in product((-1,1),repeat=2)]
for i,j in product(range(4),repeat=2):
    assert sum(v[i]*v[j] for v in vs)==4*(i==j)
for z in (0,z0/2,z0,2*z0,10*z0):
    y=min(1,z0/z) if z else 1
    val=y-B*z*y*y/A
    assert val==(1-z/(2*z0) if z<=z0 else z0/(2*z))
    for k in range(101):
        x=F(k,100)
        assert x-B*z*x*x/A<=val
    print(z,y,val)
print(A,B,z0)
