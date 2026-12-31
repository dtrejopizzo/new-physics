from fractions import Fraction as F
A=148
assert 13**2>A
assert 1200*F(22,7)*3024+1200**3//2<900000000
assert 16*1512**2<6100**2
assert 2*(49+97*15//2)+1==1553
upper=13*15*900000000//6+16*1512
lower=F(9999,10000)*F(1553,2)
assert lower>776
print('scattering energy upper',upper-16*1512)
print('total upper',upper)
print('total lower',lower)
