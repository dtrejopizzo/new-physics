from fractions import Fraction as F
L=100000
err=F(20000,L**2)+F(72,L**3)
moment=(7**2+2*(2*F(7,2)**2+8))/16
assert 2*moment/100000<F(12,1000)**2
u=F(12,1000)+634*err
l=F(30,1000)-896*err
assert l>2*u>0
assert F(1,1)/F(11,4)>F(1,2)/F(9,4)
print('moment',moment,'upper',u*u,'lower',l*l,'ratio floor',l*l/(u*u))
