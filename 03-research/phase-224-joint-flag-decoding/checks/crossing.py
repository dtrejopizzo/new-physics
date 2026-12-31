from fractions import Fraction as F
def data(b):
    p=F(1,4)+4*b**4
    return p,8*b**4
def test(b):
    p,a2=data(b)
    return a2*(1-p)**2-(F(3,4)-p)**2
p,a2=data(F(45,100))
assert 4*(F(1,2)-p)**2 < F(31,100)**2*a2
assert p*p+2*p<1
assert F(37,100)**2<F(14,100)
assert (F(37,100)-F(31,100))**2>F(31,100)**4/4
assert F(92,100)**2<1-F(14,100)
assert 18*F(14,100)<F(92,100)*F(192,100)**2
lo,hi=450000000000,451000000000
while hi-lo>1:
    mid=(hi+lo)//2
    if test(F(mid,10**12))<0:
        lo=mid
    else:
        hi=mid
assert test(F(lo,10**12))<0<test(F(hi,10**12))
print('strict crossing bracket in trillionths',lo,hi)
z,e,r,s,d,D,k=map(F,('0.14','0.0024','0.92','1','0.13','0.28','1.53'))
# r+s >= 1.92 follows by concavity at fixed x²+y².
assert F('0.31')**4/4<e
assert 144*z*e < (d*r*(r+s))**2
assert (2+d)*d<D
assert (2+d)**2 < k*k*(2-D*D/2)
assert 2*k*k*z<r*(r+s)**2
print('polar residual bounds OK')
