from fractions import Fraction as F
from itertools import product
for n in range(2,6):
    for i,j in product(range(n),repeat=2):
        if i==j: continue
        for a,b in product(range(n),repeat=2):
            coeff=[int(k==i)-int(k==j)-int(k==a)+int(k==b) for k in range(n)]
            assert all(x%4==0 for x in coeff)==((i,j)==(a,b))
for L in range(1,19):
    D=2**L
    N=D**3
    visits=terms=bound=0
    for i in range(L//2+1):
        r=2**i
        s=2*D//r
        n=N//(4*r)
        visits+=2*n
        terms+=r*s
        bound+=F(r*s,n*r*r)
    assert visits<=N and bound<=F(32*D,N)
    bits=2*terms*(2*N+1).bit_length()
    if L>=7: assert bits<=N
    if L in (3,7,12,18):print('D, copies, bits',D,N,bits)
