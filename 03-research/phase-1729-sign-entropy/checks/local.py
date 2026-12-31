from fractions import Fraction as F
from itertools import product
from math import factorial
ln2lo=2*sum(F(1,(2*i+1)*3**(2*i+1)) for i in range(7))
t=F(94000,99994)
b=2*t-(t-F(1,2))*ln2lo
print('matched upper millionths',int(10**6*b)+1)
assert b<F(15751,10000)
assert 2-ln2lo/2<F(16535,10000)
q=F(1627232,10**6)
s=F(7,1000)
r=100000*(s*(q-b)-4*s*s/(1-4*s))
print('exponent lower thousandths',int(r*1000))
assert sum(r**i/factorial(i) for i in range(60))>10**7
for n in range(1,10):
    # Two-axis contraction example with one aligned eigendirection
    vals=[F(2*sum(a)**2,n) for a in product((-1,1),repeat=n)]
    assert sum(vals)==2*2**n and max(vals)==2*n
print('aligned rank-one quadratic stress through nine')
