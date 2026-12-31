from math import comb
from fractions import Fraction as F
def m(n,j):
    if j<0 or j>n or (n-j)%2: return 0
    k=(n-j)//2
    return comb(n,k)-(comb(n,k-1) if k else 0)
ties=[]
for n in range(2,9):
    for j in range(n%2,n+1,2):
        p,q=m(n-1,j-1),m(n-1,j+1)
        assert p+q==m(n,j)
        if p==q and p>1:
            ranks=[m(n-3,j+d) for d in (-1,1)]
            assert ranks[0]*(p-ranks[0])!=ranks[1]*(q-ranks[1])
            ties.append((n,j,p,ranks))
print('equal nontrivial parents, doubled spin',ties)
assert m(8,2)==28 and m(6,2)==9 and m(8,2)-m(6,2)==19
assert max(m(n,j) for n in range(1,8) for j in range(n+1))==14
assert 58*F(314,100)/4>45
print('memory and bit capacity',m(8,2),'readout ranks',9,19)
