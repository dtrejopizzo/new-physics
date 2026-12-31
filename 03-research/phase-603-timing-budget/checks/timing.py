from fractions import Fraction as F
# example inversion disk radius 3 and support frequency 2
D=2**32
r=F(5,2)
L=10*(200*D+10)
assert F(2,1)/r==F(4,5)
assert L/5>200*D+6
assert (2*L+4)>L/r
# M=4 and a catalog of 100 scalar effects
m=100
p=F(4,(m+2)**2)
assert (1+p*(m+2)**2)*F(22,14)**2<16
assert p*(1-p)>F(19,1000)**2
print('100 fixed real effects, rms 4: risk above 0.019 for all sample sizes')
print('inverse multiplier tail exponent check passed')
