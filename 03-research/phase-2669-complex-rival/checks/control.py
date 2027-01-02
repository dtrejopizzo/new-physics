"""Exact inequalities on taper tails and classical randomization."""
from fractions import Fraction as Q
R=256
tail2=Q(4,9)*37*Q(11,7)**2/R**3/(1-Q(8,R)**2)**2
assert tail2<Q(1,500)**2
eps=Q(1,10**10)
d=Q(1,50000)
assert Q(7,2)*tail2+4*eps<d
# entrywise errors for probabilities and both coefficients
assert 16*d<Q(4,10000)
assert Q(13,100)-16*d>Q(129,1000)
# difference matrix A
assert 4*d<Q(1,1000)
# solve row coefficients, infinity operator bound on A-inverse
err=(16*d+Q(1,10)*4*d)/(Q(8,5)-4*d)
assert err<Q(1,1000)
for b,q in [(Q(101,1000),Q(19,20)),(Q(1,1000),Q(1,20))]:
    assert b/q<Q(9,10)*Q(129,1000)
a=Q(1599,1000)
assert Q(2,17999)+Q(1,16000)<Q(132,10000)**2
assert Q(2,8000)<Q(159,10000)**2
assert (Q(291,10000)/a)**2+Q(9,100)*(100000*eps)**3<Q(183,10000)**2
print('tail squared < 4e-6, word error < 0.0004')
print('inverse row component error < 0.001, common noise share >= 0.1')
print('signal RMS < 0.0183')
