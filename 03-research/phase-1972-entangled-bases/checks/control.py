from fractions import Fraction as Q
from itertools import product

def parity(x):
    return (-1)**bin(x).count('1')
count=0
for n in range(1,7):
    N=2**n
    for mask in range(1,N):
        for x in range(N):
            for i in range(n):
                y=x^(1<<i)
                assert (1-parity(x&mask)*parity(y&mask))//2==((mask>>i)&1)
                count+=1
    # X,Y overlap squared via unnormalized Gaussian integers.
    for z in range(N):
        a,b=1,0
        for j in range(n):
            s=1-2*((z>>j)&1)
            a,b=a-s*b,b+s*a
        assert Q(a*a+b*b,N*N)==Q(1,N)
    assert len({sum((1-2*((x>>j)&1))*(1<<j) for j in range(n)) for x in range(N)})==N
# Ky Fan product inequality for diagonal rational factors.
for n in range(1,9):
    masses=sorted((3**(n-bin(x).count('1')) for x in range(2**n)),reverse=True)
    joint=sorted((m*t for m,t in product(masses,[1,2,5])),reverse=True)
    for d in range(1,2**n+1):
        assert sum(joint[:d])<=8*sum(masses[:d])
print(count,"parity checks, 126 complementary overlaps, 510 rank bounds passed")
