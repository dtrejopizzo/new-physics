from fractions import Fraction as F
from itertools import product
from math import comb
for r in (F(1,4),F(1,2),F(3,4)):
 for n in range(12):
  s=sum(comb(n,j)*r**j*r**(n-j) for j in range(n+1))
  assert s==(2*r)**n
for a in (F(1),F(1,64)):
 eps=a/8
 assert 2*eps<=a/2
assert 64*4*F(65,6)<3000
print('36 binomial sums checked')
print('risk coefficient',64*4*F(65,6))
