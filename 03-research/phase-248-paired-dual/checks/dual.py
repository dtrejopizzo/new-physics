from fractions import Fraction as F

def bracket(square,lo,hi):
    assert F(lo)**2 < square < F(hi)**2

bracket(F(27,64),'.649519052','.649519053')
bracket(F(1,2),'.707106781','.707106782')
bracket((1+F(19,25)**2)/4,'.628012738','.628012739')
bracket(F(7,4)**3/12,'.668292','.668293')
C=F('.649519052')
Q=F('.707106782')
r=F(5,8)
assert F('.2986239') < (C-r)/(Q-r)
assert (F('.649519053')-r)/(F('.707106781')-r)<F('.298624')
v=F('.298624')
assert (1-v)*(C-F('.628012739')) > v*F(2,5)/8
for z in (F(2,5), F(1,2)):
    assert (1-v)*2*z*(C-r) > v*(F('.668293')+z/16-C)
print('plateau bound in (0.2986239,0.298624); affine endpoint margins positive')
