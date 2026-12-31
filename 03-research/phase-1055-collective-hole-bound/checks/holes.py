from fractions import Fraction as F
from math import comb
d=F(4,5)
assert (6-3)**2>8
for M in [2,10,32]:
    for r in range(1,M+1):
        tail=sum((r-i)*comb(M,i)*d**i*(1-d)**(M-i) for i in range(r))
        assert tail>=max(r*(1-d)**M,r-d*M)
    print('M, last-rank deficit floor',M,(1-d)**M/4)
for M,r in [(100000,90000),(50000,45000)]:
    assert (r-d*M)/(4*r)==F(1,36)
    print('M, missing, floor',M,r,F(1,36))
