"""Exact checks of FR1, FR2 and the finite-shot inequalities in FR3–4."""
from fractions import Fraction as Q
from itertools import combinations

pairs = list(combinations(range(4), 2))
def complement(pair):
    word = sum(1 << j for j in pair)
    sign = 1
    for j in reversed(range(4)):
        sign *= (-1)**bin(word & ((1 << j)-1)).count("1")
        word ^= 1 << j
    return tuple(k for k in range(4) if word & (1 << k)), sign

for pair in pairs:
    other, sign = complement(pair)
    assert set(other).isdisjoint(pair)
    assert complement(other) == (pair, sign)
print("complement signs in lexicographic order", *(complement(p)[1] for p in pairs))
# Gaussian integer pairs, twice the normalized wedge coefficients.
for s in (-1, 1):
    z = {(0, 2):(1, 0), (0, 3):(0, s), (1, 2):(0, 1), (1, 3):(-s, 0)}
    assert sum(x*x+y*y for x,y in z.values()) == 4
    for p in pairs:
        q, sign = complement(p)
        assert tuple(sign*x for x in z.get(p,(0,0))) == tuple(-s*x for x in z.get(q,(0,0)))
print("both passive extremizers verified")
t = Q(1,8)
v = Q(99,100)
assert 1-Q(4,20**2) >= v*v
info = 1/((1-t)*(2+t))
assert info == Q(64,119)
upper = (Q(1,80000)+(1+t*t)*(1-v*v)/10000)/(v*v)
lower = 1/(100000*info + 64*10)
assert upper < Q(15,10**6) < Q(18,10**6) < lower
print("conditional paired MSE at most", upper)
print("passive minimax MSE strictly above", lower)
