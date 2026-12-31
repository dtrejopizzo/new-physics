from fractions import Fraction as F
Q = F(899,1000)
assert F(9,10)-F(55,100000)**2 > Q
e = F(17,10000)
assert F(1,30)/Q/256*F(16,9)*F(32,5) < e
lo, hi = F(866,1000), F(867,1000)
assert lo**2 < F(3,4) < hi**2
assert e/6 < F(17,1000)**2
upper = F(54,100)*(hi+(1-lo)*e+F(17,1000)+e/(4*(lo-F(1,2))))
lower = F(3,5)*Q*(1-F(22,49)**2/2)
assert upper < F(48,100) < lower
print('five upper', upper, 'six lower', lower)
