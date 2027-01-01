from fractions import Fraction as F
from itertools import product
g,k=F(3,5),F(4,5)
for r,y,z in product((-1,1),repeat=3):
    yp,zp=z,-y
    assert (r*z*k,-y*g)==(r*yp*k,zp*g)
    for t in (F(1,8), F(-1,6), F(1,7)):
        r1=k*t/g
        r2=k*2*t/(g*(1-t*t))
        assert 1-2*r1/r2==t*t
for i in range(211):
    m=F(i,210)
    d=min(F(1,7),(1-m)/4)
    h=(1-2*d)/5
    assert h>=d and m<=1-4*d
    assert 2*h==(F(2,7) if m<=F(3,7) else (1+m)/5)
    assert (h==F(1,5))==(m==1)
t,u=F(1,8),F(1,7)
w,a=F(3,4),F(1,2)
wp2=w*w*t*t*(1+u*u)/(u*u*(1+t*t))
ap=a*u/t
assert F(1,4)<=wp2<=1 and ap==F(4,7)
assert ap*ap*wp2/(1+u*u)==a*a*w*w/(1+t*t)
assert u*u*wp2/(1+u*u)==t*t*w*w/(1+t*t)
print('8 record permutations, signed tangent inversion, 211 budget powers and sorter collision pass')
from math import comb
for correct in (F(3,5),F(4,5)):
    def sign(j):
        n=2*j+1
        return 1-2*sum(comb(n,k)*correct**k*(1-correct)**(n-k) for k in range(j+1))
    for m in (2,5,10):
        probs=[F(1,j**3)-F(1,(j+1)**3) for j in range(1,m+1)]
        assert sum(probs)==1-F(1,(m+1)**3)
        assert sign(0)+sum(p*(sign(j)-sign(j-1))/p for j,p in enumerate(probs,1))==sign(m)
print('six finite repeat telescopes pass')
