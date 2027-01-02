from fractions import Fraction as F
from itertools import product
L,G=3,4
t=F(1,7)
for locked in (False,True):
    paths=[(i,)*G for i in range(L)] if locked else list(product(range(L),repeat=G))
    assert all(sum(h[r]==i for h in paths)*L==len(paths) for i in range(L) for r in range(G))
    ns=[sum(x==y for x,y in zip(h,k)) for h,k in product(paths,repeat=2)]
    mean=F(sum(ns),len(ns))
    second=F(sum(n*n for n in ns),len(ns))
    moment=sum((1+t)**n for n in ns)/len(ns)
    assert mean==F(4,3) and second==F(16 if locked else 8,3)
    assert moment==(1+((1+t)**G-1)/L if locked else (1+t/L)**G)
    print(locked,mean,second,moment)
