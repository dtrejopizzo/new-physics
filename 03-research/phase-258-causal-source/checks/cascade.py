from fractions import Fraction as F
from math import factorial
d=F(1,1024)
eta=1-d
tau=eta**2
t=F(21,25)
A=(1-t*t)/(1+2*t+2*t*t)
e=(A+2-2*t)/4
assert 1-tau*(1-e)<F('.1')
assert (tau*(1+t))**2*A>F('.492')**2
assert tau>F('.998')
assert 10*F('.694')<7
assert sum(F('.694')**i/factorial(i) for i in range(6))>2
assert 2*F(22,7)**2 < F(9,2)**2
# maximum of x^2/(d+x^3/(3L)) cubed
L=F(9,2)
assert (6*L)**2/(27*d)<31**3
assert 31**3<144**2*4 and L*32==144
assert 6**2>31 and 6+F(144,10)<21
assert F(1,4*40**2)<F('.000157')
assert F(1,4*40)==F('.00625')
print('per port action < 7, peak rate < 31, coupling slew < 144')
print('source weight outside band <= 1/6400, absolute offset moment <= 1/160')
print('tau > 0.998; unconditional delta < 0.100 and L > 0.492')
