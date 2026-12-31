from math import gcd
from fractions import Fraction as F
for w in range(-16,17):
    for n in range(abs(w),33,2):
        assert (w+n)%2==0
assert gcd(2,4)==2
assert 130*2*255==66300
assert 2*sum(range(256))==65280
assert F(1,200)*2==F(1,100)
print('serial sections per selected slot',255)
print('installed segments per slot across both tags',2*256*255)
print('installed bias exposures per slot',2*sum(range(256)))
print('attempted serial sections at cap',130*2*255)
assert 5999992+49999+255==6050246
