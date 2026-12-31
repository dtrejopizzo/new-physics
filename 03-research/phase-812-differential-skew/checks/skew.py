from fractions import Fraction as F
from itertools import product
b=F(2,5)
c=F(10,17)
e=F(3,1000)
A=1-2*b*b
assert b==c*A
p=A/(1+A)
assert p*c-(1-p)*b==p-(1-p)*A==0
assert 1-2*(b+e)**2>=F(3,5)
L=max(2,(1-c)/c,2/b)
gap=(1-c)*F(3,8)-((1-c)*4/c+2*L)*3*e
assert gap>0
print('pair',b,c,p,'triple slack',gap)
for i,j,k in product(range(21), repeat=3):
    z=-(b+e)+(1+b+e)*i/20
    u=c+(1-c)*j/20
    v=c+(1-c)*k/20
    # For z positive use sqrt(uv)>=min(u,v) only for the nonnegative floor.
    # Test endpoint inequalities at w=sqrt(uv) by squaring if needed.
    h=2*z*z-1
    g0=-c*h+3*e
    for y in (u,v):
        dist=y-c if z>=0 else 1-y
        r=dist/L-g0
        if z>=0:
            assert r<=0 or z*z*u*v>=r*r
        else:
            assert r<=0 and z*z*u*v<=r*r
print('endpoint grids',21**3)
