from fractions import Fraction as F
from math import factorial
assert sum(F(8**i,factorial(i)) for i in range(20))>2500
tail=(8*F(22,7)**2+320)/(2*3*40)**2
tau=F(2499,2500)-tail
assert tau>F('.99267')
h=F(2499,2500)**2
t=F(17,20)
A=(1-t*t)/(1+2*t+2*t*t)
e=(A+2-2*t)/4
assert 1-h*tau*(1-e)<F('.1')
assert (h*tau*(1+t))**2*A>F('.473')**2
kB=F('1.380649e-23')
planck=F('6.62607015e-34')
T=F('4e-10')
assert kB*F('.3')*T/planck<3
assert 64/T==160*10**9 and 16/T==40*10**9
assert 104*planck/T < F('1.08e-3')*F('1.602176634e-19')
print('band [24,104]; overlap squared > 0.99267')
print('including blocked trials: delta < 0.100, L > 0.473')
print('400 ps, 300 mK: theta < 3; carrier 160 GHz; upper energy < 1.08 meV')
