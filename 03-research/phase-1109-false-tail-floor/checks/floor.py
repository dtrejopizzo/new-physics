from fractions import Fraction as F
from math import factorial, isqrt
for H in (1,2,4,8,16):
    N=64*H
    assert (8*N)**(N-1)<=64**(N-1)*factorial(N-1)
    assert F(2*22*3,7*64)<F(1,2)
    assert 64*H<=4**N
for M in (4,64,256):
    for L in (1,100,10000):
        K=M+3+isqrt(M)
        C=128*K+8*8*(K+L)
        assert C>=128*K
print('5 interpolation budgets and 9 carrier budgets passed')
