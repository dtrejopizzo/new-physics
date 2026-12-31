from fractions import Fraction as F
J=64
l=F(702352223,708495360)
L=(1+l)/2
c=F(10,11)
f=F(100000,92320)
d=(1+3*c/4)/2
B=f*((7*d/c**2-8*l*l)/L**2-1)/2+100000*(1-L)**2/4
C=f*(F(3,2)+F(50,152)+(1+d/2)/(c*L)**2)
u=f/(8*J*(c*L)**2)
assert C<F('3.86') and B<F('-.47') and u<F('.00259')
assert C+19*u<F('3.91') and B+31*u<0
assert 2*F(13,8)**2+2*(F(65,64)/(c*L))**2<16
assert 128*11540==1477120
for j in range(9):
    assert sum(2*i+1 for i in range(J-j,J+j+1))==(2*j+1)*(2*J+1)
print('added multiplier',u,'constant upper',C+19*u,'quadratic coefficient upper',B+31*u)
print('with label error < 3.914')
