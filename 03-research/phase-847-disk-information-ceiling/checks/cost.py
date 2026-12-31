from fractions import Fraction as F
n=100000
a=F(7,50)
assert 2*a*a<F(1,25)
lower=4/(F(25*n,64)+2*F(22,7)**2/a**2)
assert lower>F(99,10**6)
assert 316**2<n and F(4,317**2)<F(40,10**6)
assert F(99,40)==F('2.475')
print('coded lower > 99/1000000, direct upper < 40/1000000')
