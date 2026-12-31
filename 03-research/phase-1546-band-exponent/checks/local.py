from fractions import Fraction as F
from math import isqrt
N=10000
D=10**10
def bounds(r):
    k=1-r*r
    def val(j):
        q=k*k*(N*N-j*j)/(N*N-k*j*j)
        return isqrt(q.numerator*D**2//q.denominator)
    m=sum(val(j) for j in range(1,N))
    return F(m,N*D),F(m+val(0)+N,N*D)
# H=5, D_slew=100, a in (.9117,.9118)
lo=bounds(F(9118,50000)+F(1,20))[0]
hi=bounds(F(9117,50000)+F(1,20))[1]
assert 0<lo<hi<1 and hi-lo<F(2,10000)
print('rate lower and upper millionths',lo*10**6//1,-(-hi*10**6//1))
