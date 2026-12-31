from math import comb
from fractions import Fraction as Q
for n in (4,9,18,36,72):
    a=[comb(2*n,n+j) for j in range(n+1)]
    assert a[0]+2*sum(a[1:])==4**n
    for l in range(1,5):
        assert Q(a[l],a[0])>=Q(comb(8,4+l),70)
        assert 0<l<9-l
    assert all(a[j]<=a[0] for j in range(n+1))
    for j in range(1,n+1):
        ds=sorted(abs(j-k) for k in range(1,n+1) if k!=j)
        assert all(2*d>=i for i,d in enumerate(ds,1))
    print(n,n*n,Q(a[4],a[0]))
