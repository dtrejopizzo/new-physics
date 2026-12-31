from fractions import Fraction as F
from math import comb
assert F(7,44)>F(39,100)**2
assert 44/F(39,100)<113
assert 2000-44-1000-113==843
assert (4000*9)**2 < 3*(1300*16)**2
assert F(12,6000)+F(2,250)==F(1,100)
assert F(2,252-2)==F(8,1000)
assert 400*sum(comb(6000,k)*251**(6000-k) for k in range(9))<252**6000
assert 400*comb(6000,9)*F(12,70000)**9<1
print('chirped threshold >843 and <=1300, TV allowance .01, calibration tails <1/400')
