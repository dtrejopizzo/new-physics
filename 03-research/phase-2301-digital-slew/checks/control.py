from fractions import Fraction as F
assert 3-2*F(15,16)-2*F(3,4)+F(1,16)==-F(5,16)
assert 2-F(1,8)==F(15,8)
assert 2+F(1,2)-F(1,8)==F(19,8)
assert F(15,16)-F(3,4)>0
assert 10-7+1==4
print('strip allocation and Fisher exponents checked')
