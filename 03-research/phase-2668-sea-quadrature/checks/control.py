"""Rational bounds using 3 < pi < 22/7. Dimensionless time and energy."""
from fractions import Fraction as F
from math import factorial
eps=F(1,10**10)
assert sum(F(24**k,factorial(k)) for k in range(41))>1/eps
R=256
d=F(1,40)
assert 13*(F(22,7)/2)**2 < (R*d)**2
eta=F(4,5)
# one-particle response of parity, including thermal perturbation
sea=F(1,4)-2*d-eps
err=F(71,1000)
assert err**2>2*(2*d)**2
floor=8*eta**2*(sea/2-(F(1,4)+2*d+eps)*err)-200*eps
a=F(38,100)
assert floor>a
# Simultaneous row synthesis
K=F(26,10)
assert K*K>4*F(5,3)
deriv=K*(5+F(1,R))+K**3/2
assert deriv<22
n,m=17999,8000
assert 2*(n+4*m)+2==100000
# centered contrast error squared and slope error times radius squared
v=F(2,n)+F(1,2*m)
w=F(2,m)
assert v<F(132,10000)**2 and w<F(159,10000)**2
rms=F(291,10000)/a
assert rms**2+F(9,100)*(100000*eps)**3<F(77,1000)**2
print('slope floor >',a,'coupling caps',K,22)
print('RMS below 0.077, ideal disk radius 0.3')
print('signal-only risk fraction above',1-100000*200*eps)
