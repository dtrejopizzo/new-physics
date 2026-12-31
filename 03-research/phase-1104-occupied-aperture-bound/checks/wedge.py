from fractions import Fraction as F
from itertools import combinations
def det(rows):
    if not rows:
        return 1
    return sum((-1)**j*x*det([v[:j]+v[j+1:] for v in rows[1:]]) for j,x in enumerate(rows[0]))
def u(i,j):
    return (-1)**bin(i&j).count('1')
count=0
for r in range(4):
    for I in combinations(range(8),r+1):
        for b in (6,7):
            for c in (6,7):
                def minor(cols,rows):
                    return det([[u(i,j) for j in cols] for i in rows])
                a=list(range(r+1))
                lhs=sum(F(minor(a+[c],I+(j,))*u(j,b),8) for j in range(8) if j not in I)
                assert lhs==minor(a,I)*(b==c)
                count+=1
print(count,'signed Walsh wedge contractions passed')
