from fractions import Fraction as F
from itertools import product
def transfer(x,reverse):
    sign=1
    for j in ((0,1,3,2) if reverse else (2,3,1,0)):
        if bool(x&(1<<j)) != (j<2 if reverse else j>=2):
            return x,0
        sign*=(-1)**bin(x% (1<<j)).count("1")
        x^=1<<j
    return x,sign
for x in range(16):
    for r in (False,True):
        y,a=transfer(x,r)
        assert a==int(x==(3 if r else 12))
        if a:
            assert y==15-x and transfer(y,not r)==(x,1)
    for phase in (1,1j):
        p=0
        for r in (False,True):
            y,a=transfer(x,r)
            p+=a*transfer(y,not r)[1]*phase*phase.conjugate()
        assert p==int(x in (3,12))
for a,b,c in product(range(-3,4),repeat=3):
    if a:
        u=(1,0,F(-c,a))
        v=(0,a,b)
        assert tuple(u[i]*v[j]-u[j]*v[i] for i,j in ((0,1),(0,2),(1,2)))==(a,b,c)
s=F(1,8)
u=min(s/(2*s+1),s/(6*s+1),F(1,2))
v=2*s/(8*s+3)
assert (u,v,u-v)==(F(1,14),F(1,16),F(1,112))
print("16 CAR columns, both squares, 294 factorizations and exponent gap passed")
