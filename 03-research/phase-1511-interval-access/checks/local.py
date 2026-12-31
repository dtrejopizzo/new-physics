from fractions import Fraction as F
from itertools import product
for n in range(2,9):
    # each gap and candidate is a possible occupancy of the access mask
    for mask in product((0,1), repeat=2*n-1):
        runs=sum(x and (i==0 or not mask[i-1]) for i,x in enumerate(mask))
        # signed no-hit moment by summation of each independent sign
        v=F(not any(mask[1::2]))
        for x in mask[::2]:
            v*=sum(F((-1)**b,2) for b in (0,1) if not x*b)
        assert not v or (runs==n and v==F(1,2**n))
    print(n, 'slots: signed moment requires',n,'runs')
assert F(112*16,100000)==F(1792,100000)
assert F(106,10)**2>112
assert (F(116,10)/F(24,100))**2/100000<F(24,1000)
assert 1-100000*F(1,10**6)==F(9,10)
print('risk arithmetic OK')
