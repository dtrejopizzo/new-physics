from itertools import combinations_with_replacement
from math import gcd
for m in range(1,8):
    bound=max(2,2*m-1)
    # Enumerate positive and negative partitions by common sum.
    parts={}
    for k in range(1,2*m):
        for a in combinations_with_replacement(range(1,m+1),k):
            sums={0}
            for t in a:
                sums |= {t+v for v in sums}
            if sum(a)<=(2*m-k)*m:
                parts.setdefault(sum(a),[]).append((k,sums-{0,sum(a)}))
    top=0
    for group in parts.values():
        for k,S in group:
            for j,T in group:
                if k+j<=2*m and not S&T:top=max(top,k+j)
    assert top==bound
    if m>1:
        assert gcd(m,m-1)==1
        assert min(a+b for a in range(1,2*m) for b in range(1,2*m)
                   if a*m==b*(m-1))==bound
    print('bands',m+1,'max degree through',2*m,'slots',top,'blocks in 100000',100000//top)
