from fractions import Fraction as F
from math import factorial
u=[0,1,-1]
for s in [-1,1]:
    for t in [-1,1]:
        for n in [1,2]:
            assert (-n*s*u[-t%3]-n*s*t)%4==0
for m in range(2,33):
    for a in range(m):
        for b in range(m):
            for j in range(m):
                assert (a*(j-(j-b)%m)-a*b)%m==0
        if a:
            # geometric sum ratio differs from one, m-th power equals one
            assert a%m and (a*m)%m==0
assert F(867,1000)**2>F(3,4)
assert F(92,100)-F(1,100)-F(867,1000)>=F(43,1000)
assert F(96,100)-F(92,100)==F(4,100)
assert 10000*F(4,100)**2/2==8
assert sum(F(8**j,factorial(j)) for j in range(25))*F(34,100000)>1
print('signed qutrit OK; clock grids 2..32 OK; one-sided risk <340 ppm')
