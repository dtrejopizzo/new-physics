from fractions import Fraction as F
from itertools import product
count=0
for B in range(2,8):
    for e in product((-1,0,1),repeat=B):
        dq=-sum(e)
        for i in range(B-1):
            r=B-i
            assert e[i]+F(dq,r)==e[i]-F(sum(e[i:]),r)
            assert sum(int(j==i)-F(int(i<=j),r) for j in range(B))==0
            dq+=e[i]
            count+=1
for B in range(2,70):
    for r in range(1,B+1):
        assert sum(F(r,j)**2 for j in range(r,B))<=2*r
for m in range(2,22,2):
    for s,k in product(range(m+1),repeat=2):
        q=7
        physical=q+s-m//2
        for t in range(1,m+1):
            y=t*s//m-(t-1)*s//m
            assert y in (0,1)
            physical+=int(t<=k)-y
        assert physical==q+k-m//2
print(count,"phase rows, contraction and delayed discharge identities passed")
