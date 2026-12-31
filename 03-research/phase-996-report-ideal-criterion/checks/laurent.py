"""Rational controls of the singular cancellation formulas."""
from fractions import Fraction as F
from itertools import product
def T(r,x):
    return (r-x)/(r+x)
def slope(r,x):
    return -2*r/(r+x)**2
for a,b,beta,lam in product(map(F,[1,3]),map(F,[2,4]),(F(1,2),F(3)),(F(-2),F(1,3))):
    z,w=-a,-b
    A=T(a,w)
    B=T(b,z)
    # Initial affine coefficients, constant first.
    base=[lam-A-beta*B,2*a*A,beta*2*b*B]
    col0=[2*a*A,0,0]
    col1=[2*a*slope(a,w),0,2*a*A]
    col2=[beta*2*b*slope(b,z),beta*2*b*B,0]
    y=-base[2]/col1[2]
    x=-base[1]/col2[1]
    k=-(base[0]+y*col1[0]+x*col2[0])/col0[0]
    assert all(base[j]+k*col0[j]+y*col1[j]+x*col2[j]==0 for j in range(3))
    assert lam+lam*2*a*slope(a,a)==0
print('16 single and double pole controls OK')
