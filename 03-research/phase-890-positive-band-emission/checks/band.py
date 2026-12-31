from fractions import Fraction as F
B = 8
assert F(B,3) < 4 and F(1,8)+5 < 6
assert 10*F(B,3)*F(9,10) < 25
e = F(55,100000)
assert F(6,5)/(32*B**2)**2 < e**2
r = 2*F(4,5)*e
a = F(3,4)*F(9,10)*F(4,5)*F(31,32)
score = a-2*(F(1,10)+r)**2/a-r
assert score > F(48,100)
assert F(1,100)+1/(90000*F(4,100)**2) < F(2,100)
print('port absolute upper', 2*r)
print('calibrated conditional lower', score)
