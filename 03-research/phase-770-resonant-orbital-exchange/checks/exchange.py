from fractions import Fraction as F
p=F(22,7)
A=p/F('.68')
early=F(1,8)
amp=F(16,9)/p**2-(A*early)**2/4
assert amp>F('.096')
coefficient=early*amp**2-F('.000702')/2
z=F('.004')
# Divide endpoint probability difference by tau z^2.
ratio=2*coefficient-F(3,4)*z**2-2*12*z**2/4
assert ratio>F('.0015')
for q in [F(1),F('.11')]:
    print('contrast lower in trillionths',q,ratio*10*z*z*q*10**12//1)
gap=12*z*z/2
assert 100000*gap**2<F('.031')**2
print('uniform ratio lower millionths',ratio*10**6//1)
