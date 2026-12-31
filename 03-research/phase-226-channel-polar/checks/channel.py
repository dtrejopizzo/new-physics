from fractions import Fraction as F
from math import isqrt

def lower(y):
    scale=10**12
    return F(isqrt(y.numerator*scale**2//y.denominator),scale)

for b,x in [(F(421,1000),F(993,1000)),(F(425,1000),F(95,100)),(F(43,100),F(89,100))]:
    k=2*b*b
    p=F(1,4)+k*k
    m=F(1,2)-p
    vals=[(m+p*x+j*k)**2+k*k*(1-x*x) for j in (-1,1)]
    assert min(vals)>m*m
    score=p+m*x+sum(lower(y) for y in vals)/2
    assert score>1
    print(b,x,'normalized score floor in trillionths',int(score*10**12))
assert 32*420448207626**4<10**48<32*420448207627**4
