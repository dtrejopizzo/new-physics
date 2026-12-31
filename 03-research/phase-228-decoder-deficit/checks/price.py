from fractions import Fraction as F

def sign(b):
    k=2*b*b
    p=F(1,4)+k*k
    m=F(1,2)-p
    r=(3*k-p)/m
    assert 0<r<1 and m<3*k
    return (1-r)**2-8*r

lo,hi=217000000000,218000000000
assert sign(F(lo,10**12))>0>sign(F(hi,10**12))
while hi-lo>1:
    mid=(hi+lo)//2
    if sign(F(mid,10**12))>0:
        lo=mid
    else:
        hi=mid
assert sign(F(lo,10**12))>0>sign(F(hi,10**12))
print('sufficient exclusion endpoint in trillionths',lo,hi)
assert (1-F(1,9))**2<8*F(1,9)
