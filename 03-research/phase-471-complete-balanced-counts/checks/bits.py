from fractions import Fraction as F
from math import isqrt
b=F(1,10000)
def up(x):
    return F(isqrt(x.numerator*10**16//x.denominator)+1,10**8)
for N in (100000,110000,120000):
    old=sum(up(N*b/(2*(1-b)))*(up(F(1,d))+b/(1-b)) for d in (11,256))
    one=up(N*b*b/(4*(1-b)**3))
    tv=old+2*one
    print(N,-(-one*10**6//1),-(-tv*10**6//1),int((1-tv)*500000))
    if N==100000: assert tv<F(9,10)
