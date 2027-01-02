from itertools import combinations
from fractions import Fraction as F
from functools import cache
R=range(4)
M=((1,1,1,1),(1,-1,1,-1),(1,-1j,-1,1j),(1,1j,-1,-1j))
@cache
def det(o,i):
    if not o: return 1
    return sum((-1)**k*M[o[0]][j]*det(o[1:],i[:k]+i[k+1:]) for k,j in enumerate(i))
for n in range(5):
    L=list(combinations(R,n))
    for i in L:
        for j in L:
            assert sum(det(o,i).conjugate()*det(o,j) for o in L)==4**n*(i==j)
for s,c in [(1,0),(-1,1)]:
    for t,d in [(1,2),(-1,3)]:
        assert [det((c,d),i) for i in [(0,2),(0,3),(1,2),(1,3)]]==[-2,-s+1j*t,-s+1j*t,2j*s*t]
for o in combinations(R,3):
    sign=(1,-1,1,-1)[next(i for i in o if (i^1) not in o)]
    phase=sign if 2 in o and 3 in o else -1j*sign
    for pair in [((0,2,3),(1,2,3)),((0,1,2),(0,1,3))]:
        x,y=[det(o,i) for i in pair]
        assert x*x.conjugate()==16 and y==phase*x
assert det((0,1),(0,1))==-2
bound=F(886,100)+8*F(3,20)**2*100000**2*F(1,10**7)**2
assert bound<F(888,100)
print('16 patterns, coincidence amplitudes, both triple orientations OK',bound)
