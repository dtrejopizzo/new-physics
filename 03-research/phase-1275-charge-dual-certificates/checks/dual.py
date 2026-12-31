from fractions import Fraction as F
count=0
for n in range(2,32):
    for m in range(1,n):
        a=F(m,n)
        c=1-a
        v=a*c/4
        assert v*(4/a)**2==4*c/a
        assert c*c*a/4+a*a*c/4==v
        for k in range(20):
            slope=F(k,20)*4/a
            assert 4-a*slope>0 and slope*v<c
            assert (slope*v)**2==v*(slope*slope*v)
            count+=1
for u in range(-20,21):
    for g in range(-20,21):
        assert u*u-(2*u*g-g*g)==(u-g)**2
print(count,"interior slope cases and 1681 score gap identities")
