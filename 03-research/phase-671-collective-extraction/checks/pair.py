from fractions import Fraction as F
from itertools import product
for S in (1,2,4,8,16):
    n=2*S
    sym=S*(S+1)//2
    anti=S*(S-1)//2
    same=4*(n*F(4*sym+2*anti,S*S)-4)
    diff=4*(2*n-4)
    assert same-diff-16==8*(S-1)
    assert (same+diff)/2==20*S-12
    print('S, single, pair, per shot greedy limit',S,4*(n-1),(same+diff)/2,4*(n-1)+F(same-diff-16,3))
for m in range(1,14):
    total=0
    for flags in product(range(2),repeat=m):
        old=None
        for x in flags:
            if old==x:
                total+=1
                old=None
            else:
                old=x
    assert F(total,2**m)==F(m,3)-F(2,9)*(1-F(-1,2)**m)
print('greedy recurrence through 13 flags OK')
