from fractions import Fraction as F
from math import comb
loss=F(1,70000)
assert F(8,9*40**3)<loss
assert (1-loss)**6>F(99991,100000)
assert 400*comb(6000,9)*(12*loss)**9<1
assert 400*sum(comb(6000,k)*201**(6000-k) for k in range(9))<202**6000
assert 84**2*F(44,7)/1000**2<F(45,1000)
print('fixed packet loss < 1/70000, tails < 1/400, shifted transfer < .045')
