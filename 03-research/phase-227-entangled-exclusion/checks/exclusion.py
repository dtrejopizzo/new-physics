from fractions import Fraction as F
r=F(1,49)
g=F(3,4)
assert 8*r/(1-2*r-g)<F(9,10)**2
assert 8*r/g < (F(9,10)-(1-g)/g)**2
def gap(b):
    k=2*b*b
    p=F(1,4)+k*k
    return 3*k-p-(F(1,2)-p)*r
lo,hi=209000000000,210000000000
while hi-lo>1:
    mid=(lo+hi)//2
    if gap(F(mid,10**12))<0:
        lo=mid
    else:
        hi=mid
assert gap(F(lo,10**12))<0<gap(F(hi,10**12))
print('sufficient exclusion endpoint in trillionths',lo,hi)
k=2*F(209,1000)**2
p=F(1,4)+k*k
assert 3*k>p and 3*k-p<(F(1,2)-p)*r
print('negative partial transpose eigenvalue before normalization',(p-3*k)/4)
