"""Exact frame spectra, ranking and pooled two-axis ceilings for AP1827FI."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
n=16
def hist(V):
    return Counter(sum(i not in V and (i+j)%16 not in (0,1) for i in range(16)) for j in range(16))
def info(spectrum):
    assert sum(spectrum.values())==16
    assert sum(x*k for x,k in spectrum.items())==140
    return sum(F(8,9)*k*x/(16+F(2,3)*x) for x,k in spectrum.items())
original=hist(range(6))
best=hist((0,2,4,7,9,11))
shifted=Counter({8:8,F(19,2):8})
assert original=={8:9,9:2,10:5} and best=={8:4,9:12}
scores=Counter(info(hist(v)) for v in combinations(range(16),6) if sum(i%2 for i in v)==3)
assert sum(scores.values())==3136
assert min(scores)==info(original)<info(shifted)<info(best)==max(scores)
print('spectrum bins in sixteenths, information, directional normalization')
for row in (original,shifted,best):
    print(sorted(row.items()),info(row),info(row)*F(5,64))
print('enumeration',sorted(scores.items()))
m=F(5,16)
z=F(1,8)
B=F(13,10)-F(3,10)*m-z/2
cap=F(1,3)*(2-F(1,2)/B)
assert info(best)*F(5,64)<cap<F(5,9)
print('collective two-axis cap',cap,'gap',F(5,9)-cap)
