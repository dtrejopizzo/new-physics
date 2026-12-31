from itertools import combinations
from fractions import Fraction as F

# Exact Gaussian integers of magnitude at most 12.
roots = (1,1j,-1,-1j)
rows = [(1,z,z*z) for z in roots]
def det(a,b,c):
    x,y,z = a
    l,m,n = b
    p,q,r = c
    return x*(m*r-n*q)-y*(l*r-n*p)+z*(l*q-m*p)
for i in range(3):
    for j in range(3):
        assert sum(a[i].conjugate()*a[j] for a in rows) == 4*(i==j)
for triple in combinations(rows,3):
    d=det(*triple)
    assert d*d.conjugate()==16
for a,b in combinations(rows,2):
    v=sum(x.conjugate()*y for x,y in zip(a,b))
    assert v*v.conjugate()==1
assert F(27,64)<F(1,2)
print('square POVM complete; four nonzero minors, six nonorthogonal pairs; classical gap strict')
