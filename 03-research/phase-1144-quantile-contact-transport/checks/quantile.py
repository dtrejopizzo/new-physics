from fractions import Fraction as F
from math import isqrt
for d in (9,15,31,63):
    m=(d*d+d+4)//2
    q=isqrt(d**3)
    b=(d-1).bit_length()
    f=lambda j:F(1,2**(d+j))
    u=f(m-q)
    assert 2*f(m-q+1)/4==u/4
    levels=[f(m)]
    xi=0
    for j in range(1,m):
        x=u*u/m if j<=m-q+b else f(j)/4
        xi+=2*x
        levels.extend((f(j)+x,f(j)-x))
    assert len(set(levels))==2*m-1 and min(levels)==f(m)
    assert u/2**(b+2)<=xi<=2*u*u+u/2**(b+1)
    assert q-b-1>d
    assert sum((2 if j<m else 1) for j in range(1,m+1) if f(j)<u)==2*q-1
    print(d,q-b-1,2*q-1,'strong pairs and removed directions')
