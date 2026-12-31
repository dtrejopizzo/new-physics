from fractions import Fraction as F
from itertools import product
from collections import Counter
for w in product(range(3),repeat=3):
    lhs=Counter()
    for i,j in [(0,1),(1,2),(0,2)]:
        if abs(w[i]-w[j])==1:
            a=list(w)
            a[i],a[j]=a[j],a[i]
            lhs[tuple(a)]+=1
    rhs=Counter()
    if w.count(1) in (1,2):
        a=w
        if w.count(1)==1:
            a=iter([i for i in reversed(w) if i!=1])
            a=tuple(next(a) if i!=1 else 1 for i in w)
        rhs.update([a[1:]+a[:1],a[2:]+a[:2]])
    assert lhs==rhs
for s in range(3):
    r=2*s%3
    assert sorted((i,j) for i in range(3) for j in range(i,3) if (i+j)%3==s)==sorted([(r,r),tuple(i for i in range(3) if i!=r)])
x=F(9,1024)
V=(F(1,9)+2*x*(F(2,3)+F(1,32))/4)/3
eps=F(1,100000)
t=F(237,100000)-eps
E=66666*t*t/(2*(V+eps+F(2,3)*t/3))
from math import factorial
assert sum(E**i/factorial(i) for i in range(24))>100
print('27 words, 3 routing cases, TV',eps,'tail exponent',E)
