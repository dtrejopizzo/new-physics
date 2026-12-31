from fractions import Fraction as F
from itertools import product
for i,j in product(range(-16,17),repeat=2):
    def pair(k):
        return F(256-k*k,256+k*k), F(32*k,256+k*k)
    x,z=pair(i)
    y,w=pair(j)
    assert abs(x*w)+abs(y*z)<=1
for U,W in product(range(9),repeat=2):
    assert sum(U*U*x*x+W*W*y*y for x,y in [(1,0),(0,1),(-1,0),(0,-1)])==2*(U*U+W*W)
    for a,b in product((-1,1),repeat=2):
        assert (U*a)**2+(W*b)**2==U**2+W**2
for k in (2000,20000):
    r=1-2*F(304,k)**2
    assert r>0 and r*r>F(1,2)
    if k==20000:
        assert F(94,100)*(r/F(283,100)-F(1,4))>F(608,k)
for t in (F(7,2),F(9,2)):
    assert -10+2*t>=-3 and -6+2*t<=3
print('1089 product bounds, 81 angle weights, two carrier margins and pulse window passed')
