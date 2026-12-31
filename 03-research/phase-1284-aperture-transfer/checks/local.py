from fractions import Fraction as F
from math import comb
s=F(49999,50000)*(1-F(16,3*32**4))
assert 12*(1-s)<F(1,3000)
assert s**6>F(9998,10000)
n=3000
assert 400*sum(comb(n,k)*99**(n-k) for k in range(9))<100**n
assert 800*comb(n,9)<n**9
print('TV upper',12*(1-s),'contrast retention > 0.9998')
print('both calibration tails < 1/400, slots',2*(9200+2*n))
