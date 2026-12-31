from fractions import Fraction as F
from math import factorial
def lower(x):
    return sum(x**j/factorial(j) for j in range(35))
assert (4*F(92,100)**2-2)**2<2
def exponent(t):
    return 12500*t*t
assert lower(exponent(F(92,100)*F(25,1000)-F(2,1000)))*F(33,1000)>8
assert lower(exponent(F(46,1000)))>10**10
assert exponent(F(92,100)/4-F(2,1000))>80*7
assert lower(F(7))>1000
assert F(425,1000)-2*F(85,100)*F(18,1000)-F(1415,1000)*F(68,1000)>F(298,1000)
assert F(1415,1000)**2>2
assert 316**2<100000
assert 16*(F(2,316)+F(2,1000))**2+F(1,10**10)<F(12,10000)
print('false issue < 0.033, marginal pass < 1e-200')
print('contact class: abstention < 1e-10, risk < 0.0012')
