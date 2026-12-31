from fractions import Fraction as F
from math import isqrt
for M in (4,16,64,256):
    K=M+3+isqrt(M)
    for L in (2,10,100,1000):
        k=20*(K+L)
        m=(K+k+1)//2
        assert 2*m+1-k>=K
        assert K*3**L < 2**k
        assert 4*m<=44*(K+L)
for hi in (F(2,3),F(3,4),F(1)):
    for lo in (F(0),F(1,5),F(1,3)):
        w=(F(1,2)-lo)/(hi-lo)
        assert 0<w<1 and w*hi+(1-w)*lo==F(1,2)
assert F(3)*F(22,7)/32<F(1,2)
print("16 aperture budgets, 9 erasure interpolations and Taylor ratio passed")
