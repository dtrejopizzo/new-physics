from fractions import Fraction as F
A=10**14
tau=10**6
pi=F(22,7)
assert 2*40**2<57**2
assert 3*pi/(4*tau)<F(24,10**7)
assert F(57**2,64*A*A)<F(51,A*A)
assert F(23*10**7+2*tau,A)+F(1,10**10)<F(3,10**6)
assert F(425,10**6)**2+F(3,10**6)**2+F(31,10**8)<F(5,10**7)
assert F(99,100)*F(13949,10**6)**2-F(3,10**10)>F(3,5)*F(988,1000)*F(32,100000)
print('duration',tau,'support half width',2*A)
print('vector peak upper',F(57,A))
print('scalar rotation peak upper',F(24,10**7))
