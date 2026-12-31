from itertools import product
from math import gcd
for b in range(1,8):
    for order in range(1,9):
        for common in (True,False):
            hs=[]
            for e in product((-1,0,1),repeat=b):
                h=sum(e)
                # Uniform cyclic averages vanish except at multiples of order.
                survives=(h%order==0 if common else all(x%order==0 for x in e))
                if survives and h: hs.append(abs(h))
            g=gcd(*hs)
            expected=order if (common and order<=b) or order==1 else 0
            assert g==expected
            # Enumerate the phase aliases on a grid containing all these groups.
            aliases=[j for j in range(1680) if g*j%1680==0]
            assert all(2*j%1680==0 for j in aliases)==(g in (1,2))
    print(b,'slots: 16 cyclic laws and pair aliases matched')
