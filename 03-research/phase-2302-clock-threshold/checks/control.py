from fractions import Fraction as F
for k in range(3):
    assert sum(w*s**k for w,s in zip((3,-3,1),(1,2,3)))==int(k==0)
i=F(16,31)
assert 1+i*F(17,16)==F(48,31)
assert 1-i*F(3,4)==F(19,31)
assert F(48,31)-6*F(19,31)==-F(66,31)
for d in range(1,101):
    assert 4*(d+2)-2*(d+1)-2>=1
    assert 4*d+10-(4*d+7)+1==4
print('three cancellation moments, strip scales and 100 converse degrees checked')
