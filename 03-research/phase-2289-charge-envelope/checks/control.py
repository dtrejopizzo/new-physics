from fractions import Fraction as F
from itertools import product
from math import factorial
# Exact binary-representable complex amplitudes.
det=-0.25j
for z,L,R,Y in [(0,.5,-.5j,0),(.5,0,0,.5j)]:
    assert z*Y==L*R-det
    assert sum(a.real**2+a.imag**2 for a in (z,L,R,Y))==.5
    assert 4*(abs(L)*abs(R)+abs(z)*abs(Y))==1
for vals in product(range(5),repeat=5):
    p=sum(vals)
    if not p:
        continue
    tail=min(F(p,2),p-max(vals))
    assert tail*(p-tail)<=sum(a*b for i,a in enumerate(vals) for b in vals[:i])
# Direct signed Pfaffian expansion on six orbitals via recursion.
def pf(indices):
    if not indices:
        return 1
    a,*rest=indices
    return sum((-1)**j*Z[a,b]*pf(rest[:j]+rest[j+1:]) for j,b in enumerate(rest))
from itertools import combinations
for t in range(1,11):
    Z={(i,j):(i*i+j*t+3*i*j)%11-5 for i,j in combinations(range(6),2)}
    for i,j in combinations(range(3),2):
        for k,l in combinations(range(3,6),2):
            assert pf([i,j,k,l])==Z[i,j]*Z[k,l]-Z[i,k]*Z[j,l]+Z[i,l]*Z[j,k]
assert F(1,16)-5*F(1,400)==F(1,20)
assert 2*F(9,10)**2-F(2,10)==F(71,50)
assert sum(F(100000,12800)**k/factorial(k) for k in range(21))>2000
print('two saturating completions, 3124 nonzero spectra, 90 signed minors and 100000-trial tails pass')
