from fractions import Fraction as F
q = F(899,1000)
assert F(1,10)/(6*256*49*48**2) < F(1,10**8)
assert (4*F(22,7))**2*F(9,10)/(2*q) < 80
score = F(3,4)*(F(4,5)*q*(1-F(2,10**8))-F(80,2000))
assert score > F(509,1000)
s = F(48,100)
v = 100000*(s*s/(4*(1-s*s))-F(15,1000))
assert 154**2 < 4*v < 155**2
assert s*s/F(60,1000)-(1-s*s) == F(30704,10000)
print('mean lower', score, 'variance floor', v, 'minimum necessary levels 156')
