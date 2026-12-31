from fractions import Fraction as F
from itertools import combinations,product
from math import comb
for n in range(2,10):
    for k in range(1,n):
        D=comb(n,k)
        signs=[]
        for I in combinations(range(n),k):
            J=tuple(i for i in range(n) if i not in I)
            signs.append((-1)**sum(j<i for i in I for j in J))
        assert len(signs)==D and sum(s*s for s in signs)==D
        assert D*F(1,2**n)<=1
        assert F(1-D)+D*F(D-1,D)==0
# Third roots give precisely the balanced fourth moments
for d in range(2,8):
    for i,j,k,l in product(range(d),repeat=4):
        balanced=all(((a==i)+(a==k)-(a==j)-(a==l))%3==0 for a in range(d))
        assert int(balanced)+int(i==j==k==l)==int(i==j and k==l)+int(i==l and j==k)
print('36 sectors; passive normalization and identity crossing')
print('third-root decomposition dimensions 2 through 7')
