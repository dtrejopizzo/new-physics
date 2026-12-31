from fractions import Fraction as F
from itertools import combinations
from collections import Counter
for n in range(2,10):
    laws=[]
    q=F(23,250)
    for s in (0,1):
        p=Counter()
        for r in range(n):
            a=[r,s]+[0]*(n-2)
            for j in range(2,n):
                a[j]=(a[j]+j*a[1])%n
                a[j]=(a[j]+a[0])%n
            a[1]=(a[1]+a[0])%n
            assert a==[(r+j*s)%n for j in range(n)]
            for m in range(n+1):
                for J in combinations(range(n),m):
                    p[tuple((j,a[j]) for j in J)]+=q**m*(1-q)**(n-m)/n
        assert sum(p.values())==1
        laws.append(p)
    a,b=laws
    keys=a.keys()|b.keys()
    assert all((a[k]==b[k] if len(k)<2 else not a[k]*b[k]) for k in keys)
    info=sum((a[k]-b[k])**2/(2*(a[k]+b[k])) for k in keys)
    expected=1-(1-q)**n-n*q*(1-q)**(n-1)
    assert info==expected
    print(n,n*n,2*n-3,info)
    if n==6:
        assert info>q and info>4*q*q/(1-q)
        print('disk risk upper at 100000',2/(50000*info))
