from fractions import Fraction as F
from itertools import product

# Bell signs and singular value control for both determinant choices.
count = 0
for x,y,z in product(range(10),repeat=3):
    if not x >= y >= z:
        continue
    for t in (-z,z):
        eig = [a*x+b*y-a*b*t for a,b in product((-1,1),repeat=2)]
        assert sum(map(abs,eig)) == max(4*x,2*(x+y+z))
        assert sum(abs(a*x+b*y) for a,b in product((-1,1),repeat=2)) == 4*x
        count += 1
for b in (F(0),F(1,4),F(1,2)):
    k = 2*b*b
    H = [k/4]+[-k/12]*3
    assert sum(H)==0 and 2*sum(map(abs,H))==k
    assert 2*(H[0]+H[1]-H[2]-H[3]) == 2*k/3
print(count,'signed Bell checks and three unconditional harmonic checks passed')
