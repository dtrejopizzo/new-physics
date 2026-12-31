from fractions import Fraction as F
from itertools import product
# Exact signed slack identity for both contact types in one coordinate
vals=[F(i,3) for i in range(-6,7)]
for cap,s,z,w,y in product((F(2),F(3)),(-1,1),vals,vals,vals):
    slack=w*w/cap+z*z*(cap-s*y)-s*(2*z*w-y*z*z)
    assert slack==(w-s*cap*z)**2/cap
print('signed completion identities',4*len(vals)**3)
