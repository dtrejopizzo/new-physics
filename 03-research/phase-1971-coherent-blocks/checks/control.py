from fractions import Fraction as Q
from itertools import product
from math import comb
assert 4*(Q(160,159)**2-1)<1-Q(419,517)-Q(1,10)
def mul(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))
                 for i in range(2) for j in range(2))
def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))
def tr(a):
    return a[0]+a[3]
x=(2,1,1,3)
y=(4,-1,-1,2)
for i,j in product(range(-5,6),repeat=2):
    K=(10,i,j,11)
    inv=tuple(Q(v,110-i*j) for v in (11,-i,-j,10))
    assert tr(mul(sub(mul(y,K),mul(K,x)),inv))==tr(y)-tr(x)
count=0
for n in range(1,9):
    for w in product((0,1),repeat=n):
        assert sum(w)+sum(1-a for a in w[::-1])==n
        assert sum(comb(n,i) for i in range(sum(w)+1))>=1
        count+=1
    for k in range(n+1):
        assert sum(sum(w)<=k for w in product((0,1),repeat=n))==sum(comb(n,i) for i in range(k+1))
print("121 trace identities, 510 word pairs, 44 mask counts and inverse margin passed")
