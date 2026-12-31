from fractions import Fraction as F
# pi in (3,22/7), exp(1/8) <= 8/7, sqrt(2)<1.415
assert F(22,7)*F(8,7)**2<5
assert F(1415,1000)**2>2
assert 2*F(707,1000)**2<1
assert 10*F(1415,1000)/(1-F(708,1000))<49
assert 100*2<15**2
assert 8*F(9,10)**2>1
assert 4*F(23,24)**2/(2*F(22,7))>F(58,100)
assert 2*F(708,1000)**2>1
assert 2*2+2*49+8*3+2*2<132
print('compression <= 5b; shell constant <49; response norm <15; leading diameter coefficient >0.58')
