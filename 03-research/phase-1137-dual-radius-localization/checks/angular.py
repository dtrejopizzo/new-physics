from fractions import Fraction as Q
from itertools import product,combinations
pairs=list(combinations(range(3),2))
def value(p):
    return sum(p[i]*p[j] for i,j in pairs)
n=0
for a in product(range(1,6),repeat=3):
    cand=[Q(1,4*a[i]*a[j]) for i,j in pairs]
    if 2*max(a)<sum(a):
        h=sum(a)**2-2*sum(x*x for x in a)
        p=[Q(sum(a)-2*x,h) for x in a]
        assert sum(x*y for x,y in zip(a,p))==1 and value(p)==Q(1,h)
        cand.append(value(p))
    for i in range(9):
        for j in range(9-i):
            p=[Q(x,8*y) for x,y in zip((i,j,8-i-j),a)]
            assert value(p)<=max(cand)
            n+=1
print(n,'rational simplex comparisons')
