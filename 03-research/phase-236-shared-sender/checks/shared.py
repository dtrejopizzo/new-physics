from fractions import Fraction as F

def test(b):
    k = 2*b*b
    m = F(1,4)-k*k
    P = 2*k*k
    h = k-m
    r = P*P-h*h
    assert r == m*(2*k-2*P-m)
    assert 0 < h < P
    return h**4-(P*m+r)*r

assert test(F('.392023')) < 0 < test(F('.392024'))
assert test(F('.348521')) < 0 < test(F('.401121'))
print('perpendicular exclusion root in (0.392023, 0.392024)')
