from fractions import Fraction as F
assert 32/(F(25,4)-36*F(1,64))<6
assert 2*F(1,5)/(1-F(1,5))==F(1,2)
assert 2*(F(5,2)**2)*3<80
assert 80*F(1,32)**2<F(1,4)
assert (F(7,2)**2+8)/4<6
assert 3*6*(8+8+16)==576
print('Hellinger coefficient 80, lower 1/4096, upper 576')
assert 3*25<80
