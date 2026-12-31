from fractions import Fraction as F
from math import comb, factorial
x=F(112,9)
assert x==16*(1-F(16,72))
loss=1/sum(x**j/factorial(j) for j in range(40))+F(22**2,16384**2)
assert loss<F(1,150000)
assert (1-loss)**6>F(99995,100000)
n=6000
assert 400*sum(comb(n,k)*201**(n-k) for k in range(9))<202**n
assert 400*comb(n,9)*F(12,150000)**9<1
print('loss < 1/150000, retention > .99995, both tails < 1/400')
