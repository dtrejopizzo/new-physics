from fractions import Fraction as F
from itertools import product
count=0
for i,j,k in product(range(1,11),range(10),range(-10,11)):
    t,r,l=F(i,10),F(j,10),F(k,10)
    z=(1-t)/(1+t)
    a=1-r*r
    s2=1-z*z
    det=a*(1-l*l*r*r)-(l*a*z)**2
    assert det==a*(1-l*l*(r*r+a*z*z))>=a*a*s2>0
    x,y=F(2,3),F(-3,7)
    st=r*(z*x+l*y)
    raw=x*x+st*st/s2-(s2*r*x+z*st)**2/s2+y*y+2*l*y*(z*x-r*st)
    assert raw==a*x*x+2*l*a*z*x*y+(1-l*l*r*r)*y*y
    if r==0:
        assert 4/(2+2*z)==1+t
        if i==10: assert 2+2*l*z==2
    count+=1
d=F(1,25000)
g=F(9994,10000)
assert 2*F(401,10**6)**2<(1-g)**2
assert (2+2*d)/g**2<F(2003,1000)
assert 4/g**2<F(4005,1000)
assert 4*g**2/(2+2*d)>F(1997,1000)
print(count,'quadratic controls; aperture ratio > 1.997')
assert (3+d*d)/g**2<F(3004,1000)
# Integer complex phases, exact quarter-turn sums
for k in range(-3,4):
    assert sum((1j)**((j*k)%4) for j in range(4))==(4 if k==0 else 0)
print('four-phase pair control; scaled trace risk < 3.004')
