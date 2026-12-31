from fractions import Fraction as F
from math import factorial
# For interpolation on [-R,R] evaluated at modulus <=2R
assert 3*3<10
assert 3**16<7**20
# principal-angle stress: consecutive lines with a small new direction
for j in (2,8,32,64):
    t=F(1,2**j)
    c=(1-t*t)/(1+t*t)
    s=2*t/(1+t*t)
    assert c*c+s*s==1
    # orthogonal and oblique residual for column (c,s)
    # against e1 with left inverse (1,3)
    assert (c-(c+3*s))**2+s*s==10*s*s
    assert s<2*t
print('interpolation constants and exact oblique residual examples passed')
# Representative rank-two construction with nontrivial off-block coupling
u=(1,0,0,0)
v=(0,2,1,3)
e=(0,1,0,0)
f=(0,0,1,0)
for j in range(4):
    for k in range(4):
        def entry(t):
            return (u[j]+t*1j*v[j])*(u[k]-t*1j*v[k])+2*(e[j]+t*1j*f[j])*(e[k]-t*1j*f[k])
        assert entry(1)-entry(-1)==2j*(v[j]*u[k]-u[j]*v[k]+2*(f[j]*e[k]-e[j]*f[k]))
print('rank-preserving skew split checked on a four-dimensional example')
