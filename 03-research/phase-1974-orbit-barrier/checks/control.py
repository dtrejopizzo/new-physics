from fractions import Fraction as F
count = 0
for n in range(1,9):
    N = 2**n
    spectrum = [sum((2*((x>>i)&1)-1)*2**(n-i-1) for i in range(n)) for x in range(N)]
    assert sorted(spectrum)==list(range(1-N,N,2))
    for x in spectrum:
        for y in spectrum:
            assert ((x-y)%(2*N)==0)==(x==y)
            count += 1
    assert sum(F(1,2)**n for _ in spectrum)==1
    p = F(1,4096)
    assert min(p**k*(1-p)**(n-k) for k in range(n+1))==p**n
    assert (p**(-n)//N)==2**(11*n)
    assert (p**(-n))**6 > 2**(25*n)
print(count,'frequency tests passed, n=1..8, scalar floor 12 > 25/6')
