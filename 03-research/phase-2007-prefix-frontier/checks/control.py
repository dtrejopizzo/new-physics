from fractions import Fraction as Q
from itertools import product
from collections import Counter
for m,h in ((3,2),(4,3)):
    for v in list(product(range(2),repeat=m))[1:]:
        hist=Counter(tuple(sum(v[j]*z[i-j+m-1] for j in range(m))%2 for i in range(h))
                     for z in product(range(2),repeat=m+h-1))
        assert len(hist)==2**h and set(hist.values())=={2**(m-1)}
    print('Toeplitz',m,h,'OK')
D=[1,2,-1,3,-3,-2]
# Three prefix fibers of size two, block size two.
x=[d+Q(sum(D[2*(i//2):2*(i//2)+2]),2) for i,d in enumerate(D)]
for i,d in enumerate(D):
    assert x[i]+sum(y for j,y in enumerate(x) if i//2!=j//2)/4==d
assert sum(y*y for y in x)<=4*sum(d*d for d in D)
print('fiber correction OK')
for L in (8,32,128):
    R=max(5,(L-1).bit_length())
    for u in range(L-4):
        b=4**(u+1)*R-1
        for j in range(u+4,L+1):
            twice=1+R+4*b-2*4**(j-1)*R
            assert twice<=-4*(j+1)
        if u>=4:
            assert 40*4**(u-3)*R<=4**u*R
    print('L',L,'half-loss witness qubits',40*4**(L//2)*R)
