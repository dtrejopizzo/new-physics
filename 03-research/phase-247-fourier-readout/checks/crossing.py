from fractions import Fraction as F
def det(v):
    return 12*(1-v)-16*v*v
assert det(F('.5687293044'))>0>det(F('.5687293045'))
# Active two-dimensional minors at worst visibility one
assert 27-3>0 and 24-8>0
# Negative direction (x,1) in the symmetric plane at v=.569,
# x=-v/sqrt(3). Check the exact Schur complement times 4 sqrt(3).
assert det(F('.569'))<0
print('fixed square onset in (0.5687293044, 0.5687293045)')
print('active minor bounds 24 and 16')
