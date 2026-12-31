from fractions import Fraction as F
from itertools import product, permutations
from math import factorial
words=list(product((0,1),repeat=6))
a=(1,1,1,0,0,0)
b=a[::-1]
d=[y-x for x,y in zip(a,b)]
survivors=[]
for x in words:
    for y in words:
        e=[i-j for i,j in zip(x,y)]
        if x!=y and all((e[i]-e[5]*d[i])%5==0 for i in range(5)):
            survivors.append((x,y))
assert set(survivors)=={(a,b),(b,a)}
for k in range(7):
    from collections import Counter
    counts=Counter(tuple(sorted(p[:k])) for p in permutations(range(6)))
    assert set(counts.values())=={factorial(k)*factorial(6-k)}
assert 2*F(13,20)-1==F('.3')
def exp_lower(x):
    return sum(x**i/factorial(i) for i in range(120))
n,m=8000,88000
audit=n*(F('.10')*m/(n+m))**2/2
false=m*(F('.075')-F('.0375'))**2/2
miss=m*(F('.15')*(F('.75')-F('.01'))-F('.075'))**2/2
for x,k in [(audit,14),(false,26),(miss,24)]:
    assert exp_lower(x)>10**k
assert F(1,10**14)+F(1,10**24)+F(49,10**9)<F(5,10**8)
assert (n+m)*(1+2*F('.0135')+F('.00347')+F('.0034'))<100000
print('4096 matrix units; exactly two off-diagonal survivors; seven charge sectors')
print('audit error < 1e-14; passive tail < 1e-26; fresh miss < 1e-24')
