from fractions import Fraction as Q
from math import prod
from itertools import permutations
for j in range(61):
    m=Q(j,60)
    for k in range(61):
        e=Q(k,60)
        d0=min(Q(1,9),(1-m)/6)
        d1=max(Q(0),Q(1,9)-5*e/9)
        d=max(d0,d1)
        h=(1-4*d)/5
        assert 2*h==min(Q(2,9) if m<=Q(1,3) else 2*(1+2*m)/15,Q(2,9)+8*e/9)
        assert h>=d and e>=h-d
        if h>d:
            assert m>=1-6*d
        if d1>d0:
            assert e==h-d and 5*h+4*d==1
        assert (2*h==Q(2,5))==(m==1 and e>=Q(1,5))
def det(a):
    return sum((-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
               *prod(a[i][j] for i,j in enumerate(p)) for p in permutations(range(len(a))))
assert det([[j**k for k in range(4)] for j in range(4)])==12
assert det([[1,j,2**j,j*2**j] for j in range(4)])==2
q=Q(1,8)
for n in range(1,101):
    h=Q(1,n)
    w=Q(3,4)*q/(q+h/128)
    assert 0<Q(3,4)-w<=h
print('3721 budget and drift pairs, two confluent determinants and 100 mismatch bounds pass')
