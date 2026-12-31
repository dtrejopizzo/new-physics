from fractions import Fraction as F
# |dispersion| = 1/4. pi > 3 gives D <= 3/4.
h=F(1,4)
D=(2+24*h+16*h*h)/12
assert D==F(3,4)
r=F(1,5)
C=4/(1-2*r/(1-r))+8+8*r/(1-r)**2
L=(2+(1+r)/(1-r))/4
g=128
eps=1/F(256)
assert 2*D*D*(1/F(3*g**3)+1/F(6*g**2))<=eps**2
loss=2*eps*L+r**(g+1)/(1-r)
assert 1/C-loss>F(1,32)
# adjacent attraction r=1/2, versus independent train
q=F(3,8)
info=(q*(1-8*eps))**2/(q+8*eps)
assert info>F(8,25)
print('guard',g,'tail bound',eps,'stable lower > 1/32 at r=1/5')
print('r=1/2 adjacent FI lower',info,'independent full upper',F(1,4))
