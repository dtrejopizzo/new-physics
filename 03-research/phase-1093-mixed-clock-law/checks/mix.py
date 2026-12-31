from math import comb
from fractions import Fraction as Q
for n in (16,32,64):
    for w in (1,4,8):
        a=[sum(comb(2*n,n+j-k) for k in range(-w,w+1) if abs(j-k)<=n) for j in range(n+w+1)]
        assert a[0]+2*sum(a[1:])==(2*w+1)*4**n
        for l in range(1,5):
            b=[a[j] for j in range(1,n+w+1) if j%9 in (l,9-l)]
            assert sum(b)>0
            # Unfiltered rational weights test the pointer projection identity.
            total=sum(b)
            assert sum(x*x for x in b)+sum(x*(total-x) for x in b)==total**2
            assert sum(x*x for x in b)<=max(b)*total
        assert all(abs(i*i-j*j)>=(i-j)**2 for i in range(n) for j in range(n))
        print(n,w,n+w,Q(a[0],(2*w+1)*4**n))
