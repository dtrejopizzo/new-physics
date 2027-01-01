from itertools import product
def det(a):
    if not a:
        return 1
    return sum((-1)**j*x*det([row[:j]+row[j+1:] for row in a[1:]])
               for j,x in enumerate(a[0]))
# Gaussian integers represented exactly: all components below 100.
z = [1,1j,-1,-1j]
a = [[z[r*j%4] for j in range(4)] for r in range(4)]
d = det(a)
assert d.real**2+d.imag**2 == 256
for r,j in product(range(4), repeat=2):
    minor = det([row[:j]+row[j+1:] for row in a[:r]+a[r+1:]])
    assert 4*(-1)**(r+j)*minor*a[r][j] == d
print('16 corrected minors', d)
assert [x for x in product(range(5),repeat=4) if sum(x)<=4 and min(x)] == [(1,)*4]
print('unique common charge at budget four')
