from math import isqrt
from fractions import Fraction as Q
for M in range(1,513):
    for s in (1,2,3,7,23,100):
        l=min(s,isqrt(M))
        g=(M+l*l-1)//(l*l)
        low=M//g
        high=(M+g-1)//g
        assert 4*low>=l*l and high<=l*l and 4*g*low>=M
        assert g*l<=4*max(1,isqrt(M)+1,Q(M,s))
for D in (2,4,8,16):
    # For diagonal K*K, each shift occurs D times in the Weyl sum.
    w=list(range(1,D+1))
    total=sum(w[i]*w[(i+j)%D] for i in range(D) for j in range(D) for _ in range(D))
    assert total==D*sum(w)**2
    print(D,D*D,Q(1,D),total)
