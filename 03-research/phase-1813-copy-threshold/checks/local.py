from fractions import Fraction as F
from itertools import product
for m in range(2,9):
    weights = (F(9,25), F(16,25))
    # Squared overlaps of the same copy rotation in all m pairs
    ratio = sum(w**m for w in weights)
    assert ratio < 1
    eta = F(4,5)
    for x in (-1,0,1):
        probs = []
        for bits in product(range(2),repeat=m):
            s = 2*sum(bits)-m
            # independent loss on the ideal equatorial word
            q = (eta/2)**sum(bits)*(1-eta/2)**bits.count(0)
            q += (-1)**bits.count(0)*x*(eta/2)**m
            assert q >= 0
            probs.append(q)
        assert sum(probs)==1
        if x==-1:
            neg=probs
    assert sum(abs(a-b) for a,b in zip(probs,neg))/2 == eta**m
    print(m, 'TV',eta**m,'pooled relative amplitude',ratio)
