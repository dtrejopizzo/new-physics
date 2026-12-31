from fractions import Fraction as F
from itertools import product
for rates in product([F(1,10), F(1,3), F(3,4)],repeat=3):
    def mass(bits):
        p=1
        for x,r in zip(bits,rates):
            p*=r if x else 1-r
        return p
    for i,r in enumerate(rates):
        for b in product([0,1],repeat=3):
            if b[i]: continue
            c=list(b)
            c[i]=1
            assert mass(b)/mass(c)==(1-r)/r<=1/min(rates)
for R in [1,4,16,64]:
    N=64*R
    L=4096*R
    assert R*2*N*64**(2*N-2)*2**R < 2**(L//2)
    assert 4*R*R*2**R<4**N
print("324 conditional occupation ratios and 8 spectral budget inequalities passed")
