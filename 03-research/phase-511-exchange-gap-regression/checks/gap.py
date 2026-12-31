from fractions import Fraction as F
from math import isqrt
def root(x):
    return F(isqrt(x.numerator*10**16//x.denominator)+1,10**8)
pi=F(22,7)
sigma=F(1,10)
c=F(4,5)
assert 1-(2*pi*sigma)**2/2>c
M=F(1)
for total in (100000,10**8,10**10):
    m=total//4
    D=isqrt(isqrt(total))//2
    b=(total-2*m)//(D+1)
    assert (D+1)*b+2*m<=total
    delta=root(8*F(2*D+1,b)+4*(M*M+sigma*sigma)/(D+1)**2)
    risk=(3+root(F(6)))*delta/c+root(8*pi*sigma/c/isqrt(m))
    print(total,D,b,m,int(risk*10**6)+1)
