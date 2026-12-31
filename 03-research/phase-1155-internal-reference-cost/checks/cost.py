from fractions import Fraction as F
assert 2/(F(3,4)-F(1,4)-F(1,256))<5
for d in range(1,257):
    assert 2*d*d<=4*d*(d-1)+2*d<=4*d*d
for c in [1,1j,-1,-1j]:
    for b in [1,1j,-1,-1j]:
        assert 2*(c*b+(c*b).conjugate())==(c+c.conjugate())*(b+b.conjugate())+(c-c.conjugate())*(b-b.conjugate())
print('gap, product costs 1..256 and exact Gaussian unit polarization OK')
