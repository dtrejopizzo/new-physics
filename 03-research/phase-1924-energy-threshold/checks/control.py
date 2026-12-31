from fractions import Fraction as Q
from math import comb
for n in (1,2,8,32):
    d=(n+1)**2*10**4
    for k in range(n+1):
        assert Q(comb(d+k-1,k),comb(d+k,k+1))==Q(k+1,d+k)
        assert Q(k+1,d+k)<=Q(n+1,d+n)
    assert Q((n+1)**2,d+n)<Q(1,10000)
    q,t,E=Q(1,4),Q(11,10),Q(9,25)
    assert q*t<E and E==Q(3,5)**2
    print(n,d,'lower',Q(1,2)-Q(1,10000)-Q(2,100),'limiting',Q(3,5))
