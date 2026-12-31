"""Rational tail and drift budget. Exact sharp cone example."""
from fractions import Fraction as F
from itertools import product
for b in range(1,11):
    assert sum(all(x[:b]) for x in product(range(2),repeat=10))==2**(10-b)
z=F(6,1000)
tail=10*F(8,3)*z*z/2/(1-z/3)
assert tail<F(1,2000)
c=F(15,10000)+2*tail
lo=F(4,5)*(F(3,10)*F(94,100)-c-16*F(75,100000))
hi=F(4,5)*(F(1,5)+c+16*F(25,10000))
cut=F(204,1000)
assert min(cut-hi,lo-cut)>F(9,1000)
print('Sharp cone counts through 10 sites. Tail at most',tail)
print('Null at most',hi,'alternative at least',lo)
