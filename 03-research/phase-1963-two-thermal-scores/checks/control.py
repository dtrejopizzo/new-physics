from fractions import Fraction as Q
for n in range(1,10):
    N=2**n
    mids=[Q(2*j+1-N,N) for j in range(N)]
    assert sum(t*t for t in mids)/N==(1-Q(1,N*N))/3
    for i in range(10):
        b=Q(i,10)
        for w in range(n+1):
            assert (1+b)**w*(1-b)**(n-w)>=(1-b)**n
for d in range(1,4097):
    n=(d-1).bit_length()+7
    k=d.bit_length()-1
    assert 2**k<=d<2**(k+1)
    assert 128*d<=2**n<256*d
    assert Q(1,4**n)<=Q(1,3*4**k)
assert 3**2<2**4
print("9 midpoint variances, 540 prefix density comparisons, 4096 dimensions passed")
