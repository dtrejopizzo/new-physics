from fractions import Fraction as F
k=F(2,11)
assert 2*k==1-F(7,2)*k==F(4,11)
assert F(1,2)-3*k==-F(1,22)
assert 3*(F(1,2)-2*k)>2*k
assert F(11,40)*2*k==F(1,10)
for a in range(-7,8):
    for b in range(-7,8):
        assert F(a*a+b*b,2)-F((a-b)**2,2)==a*b
print('225 reciprocal square cancellations and exponent checks')
