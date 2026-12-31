from fractions import Fraction as F
L=(1+F(702352223,708495360))/2
c=F(10,11)
v=F(3,100)
extra=F(100000,92320)*2*F(63,64)*v/(8*c*c*L*L)
assert extra<F(1,100)
assert F('3.923')+extra+F('.004')<F('3.937')<F('3.94')
assert 4*c>2*v
assert 2*F(13,8)**2+2*(F(33,32)/c)**2<16
assert all(k%17 for k in range(-16,17) if k)
print('extra',extra,'upper with labels',F('3.927')+extra)
print('biased asymptotic floor',v*v/(162*64*c*c))
