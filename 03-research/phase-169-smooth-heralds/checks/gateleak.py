from fractions import Fraction as F
from math import comb
assert 4*400000*F(32,200)**16*200>F(1,1000000)
L=300
norm=F(2**16,comb(16,8))
assert norm<6
eps=F(32,L)**16
delta=F(1,200)
assert (1-delta)*(1-eps)>F(99,100)
assert 2*eps/delta<1
cost=4*400000*eps/delta
print('risk surcharge billionths',-(-cost.numerator*10**9//cost.denominator))
assert cost<F(1,1000000)
