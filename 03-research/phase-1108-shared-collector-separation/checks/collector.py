from fractions import Fraction as F
from math import isqrt
for M in [4,16,64,256]:
    K=M+3+isqrt(M)
    for L in [2,10,100,1000]:
        k=8*(K+L)
        C=32*K+8*k
        assert C-32*K>0 and C>=8*k
        assert 32*K-2*(K-1)>=30*K
        assert F(4*K,30*9*K)<F(1,2)
        assert F(4*K,3)*3**(2*L)<4**k
for lam in [F(i,16) for i in range(8,17)]:
    alpha=F(1,4)/lam
    assert alpha*lam==F(1,4) and 0<alpha<1
    assert (1-alpha)+alpha==1
print("16 carrier and sea budgets, 9 equalized intensity checks passed")
