from fractions import Fraction as F
from itertools import combinations_with_replacement
n=0
for d in range(1,18):
    for seq in combinations_with_replacement(range(4),d):
        a=seq[::-1]
        total=0
        for j in range(d.bit_length()):
            start=2**j-1
            block=a[start:2*start+1]
            cap=len(block)*block[0]
            assert len(block)*sum(x*x for x in block)<=cap**2
            if j:
                assert cap<=2*sum(a[2**(j-1)-1:start])
            total+=cap
        assert total<=3*sum(a)
        n+=1
print(n,'ordered spectra')
for d in (8,32,128,512):
    t=F(1,d**7)
    eta=F(1,d**4)
    assert eta**2/t==F(1,d)
    assert 2*(eta-t)**2>9*d*d*t*t
    print(d,eta**2/t,d*(eta-t)**2/(3*t))
