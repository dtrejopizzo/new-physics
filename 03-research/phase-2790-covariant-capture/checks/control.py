from fractions import Fraction as F
# Positive nonconstant one-row example: n starts at 1/4 and n'=n.
# e < 3 by k! >= 2^(k-1) for k >= 1, strict from k=3.
for j in range(25,76):
    n=F(j,100)
    assert n*n/4<n/4
# Bounds on the warped receiver
s=F(123,2)
b=F(7,2)
assert b*b-12==F(1,4)
assert 2*s+b*b/4<F(1261,10)
assert F(608,100)**2<37
assert s/F(608,100)+49/F(4)<F(224,10)
# Fixed-port local identity, exact complex inner products as pairs
for n in (1,4,9):
    for u in (1,2,3):
        for re in (-2,0,1):
            im=2
            r=F(re)-F(u*u*n,2)
            g2=(r*r+im*im)/n+1
            b2=n+u*u
            core=g2+r*r/(u*u)
            transverse=core/b2
            assert transverse>0
            for y in (-3,0,4):
                total=g2+(r*r+y*y)/F(u*u)
                assert total-F((im+y)**2,b2)+F(im*im,n)>=core
print('warped H caps 126.1 and 22.4 | hidden-slot and transverse controls pass')
