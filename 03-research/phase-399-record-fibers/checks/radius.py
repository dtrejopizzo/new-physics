from fractions import Fraction as F
R=F('.35')
a=F('.08')
lower=R**2*(a-a**3/6)**2
assert lower>F('.00078')>F('.000657')
print('rotation floor lower trillionths',int(lower*10**12))
for m in (2,3,4,8):
    # centered coordinate vertices e_i - 1/m
    radius=(1-F(1,m))**2+(m-1)*F(1,m)**2
    assert radius==1-F(1,m)
    print('vertices',m,'squared radius',radius,'two-point floor',F(1,2))
