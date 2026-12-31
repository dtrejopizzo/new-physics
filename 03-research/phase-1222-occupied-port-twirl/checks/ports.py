"""Exact combinatorics of the passive average and finite audit."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial
rails=range(4)
labels=[x for n in range(3) for x in combinations(rails,n)]
def sign(x,s):
    return (-1)**sum(s[i] for i in x)
for x,y in product(labels,repeat=2):
    assert sum(sign(x,s)*sign(y,s) for s in product(range(2),repeat=4))==16*(x==y)
    if len(x)==len(y):
        assert sum(tuple(sorted(p[i] for i in x))==y for p in permutations(rails))==24//comb(4,len(x))
for k,l in product(range(5),repeat=2):
    if k>=2:
        assert comb(k+1,3)<=comb(k+l+1,3)
    if l>=2:
        assert comb(l,2)<=comb(k+l+1,3)
print('Signed subset average and all 25 charge pairs verified')
target=F(341,1000)*F(4,5)*F(24,25)-F(148,25000)-F(1,2000)
assert target==F(255468,1000000)
threshold=F(2474,10000)
d=F(78,10000)
assert min(target-threshold,threshold-F(2395,10000))>d
assert 50000*d*d>3 and sum(F(3**j,factorial(j)) for j in range(9))>20
print('Target lower bound',target,'exponent',50000*d*d)
