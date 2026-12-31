from fractions import Fraction as F
# sin(pi/10)=(sqrt(5)-1)/4 > .30
assert F(22,10)**2<5
angle=F(9,10)*F(22,7)
s=F(3,10)
K=(1+angle/s)/(6*(12-1/s))
assert K<F(201,1000)
# v >= 1/25, t>=99/100 implies d*v <= c2/198
bound=((1+F(25,198))*K**2)**10
assert 4*bound<F(2,10**13)
assert 2*F(99,100)**2>1
print('weighted cross norm < 0.201')
print('visibility >= 0.99 implies pair acceptance < 2e-13')
print('50000 fixed pairs: expected successes < 1e-8')
