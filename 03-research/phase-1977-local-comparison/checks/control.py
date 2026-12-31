from fractions import Fraction as Q
from math import comb
pairs=masks=0
for n in range(1,9):
    z=[sum((1-2*((x>>i)&1))*4**(n-1-i) for i in range(n)) for x in range(2**n)]
    def first(d):
        return (d&-d).bit_length() if d else n+1
    for x in range(len(z)):
        for y in range(x):
            assert 3*abs(z[x]-z[y])>=4*4**(n-first(x^y))
            pairs+=1
        for i in range(1,n+1):
            j=first(x^(1<<(i-1)))
            if j<=n:
                assert first(x)>j if i==j else first(x)==min(i,j)
                masks+=1
    for k in range(n+1):
        p=Q(1,5)
        mass=sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k+1))
        assert mass==sum(p**bin(x).count("1")*(1-p)**(n-bin(x).count("1")) for x in range(2**n) if bin(x).count("1")<=k)
print(pairs,'pairs',masks,'selectors and 44 cutoff tests passed')
