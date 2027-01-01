from itertools import product
from fractions import Fraction as F
for n in (8,10,12):
    counts=[0]*5
    for path in product((0,1), repeat=n):
        if sum(path)<n//2:
            continue
        for sign in (-1,1):
            partial=F(0)
            stops=0
            for i,d in enumerate(path):
                partial+=d+F(sign*(-1)**i,16)
                if partial>=F(n,24):
                    partial=0
                    stops+=1
                    if stops==4:
                        counts[stops]+=1
                        break
            assert stops==4
    print(n,counts[4])
