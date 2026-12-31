from fractions import Fraction as F
from math import factorial
pi=F(22,7)
B=3*pi
C=2*B+2*B**2
assert C<197
p=F('.65')
t=F('.009')
a=F('.82')
mg=t/(1-t)
assert (1-p)*197*mg<p
def lb(x):
    return sum(x**i/factorial(i) for i in range(110))
assert lb(30000*(a*t-F('.75')*mg))>10**7
assert lb(2*30000*F('.03')**2)>10**20
assert lb(2*96000*F('.0375')**2)>10**30
assert 4/lb(F(24))<F(16,10**11)
assert 4*pi*pi/lb(F(39))<F(1,10**14)
assert 22**2>39*2*(6+F(1,6))
assert 96000*(F(1,75000)+F(1,10**7))**2+F(1,10**20)+F(1,10**30)<F(".00002")
assert 4/lb(F(24))<F(1,75000)**2
assert F(1,10**7)+B/75000<F('.00013')
assert 4*(F(4,30000)+(4*F('.00013'))**2)<F('.00054')
print('linear leakage coefficient < 197; joint null tail < 1e-7')
print('conditional on science schedule: chord risk < .00054')
