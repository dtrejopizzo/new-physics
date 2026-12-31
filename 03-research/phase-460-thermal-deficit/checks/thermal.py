from fractions import Fraction as F
from math import comb
# Exact finite-grid version of the signed fixed-edge integral.
for k in range(1,10):
    def occ(i):
        if i>=k: return F(0)
        if i< -k: return F(1)
        return F(2*k-2*i-1,4*k)
    for h in range(1,31):
        value=sum(2*occ(i)-occ(i+h)-occ(i-h) for i in range(-k-h,0))
        assert value==sum(1-2*occ(i) for i in range(h))
        assert 0<value<=h
print('270 fixed-cut identities passed')
# Polynomial a=(1-t^2)^2, derivative -4t(1-t^2)
norm=32*sum(F((-1)**i*comb(2,i),3+2*i) for i in range(3))
assert norm==F(256,105)
print('pi^4 times hot coefficient',norm/128)
print('hot ratio to interval lower bound',norm/(12*F(16,15)**2/8))
