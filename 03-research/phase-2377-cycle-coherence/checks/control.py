from fractions import Fraction as F
from math import factorial
v=F(77952581,320000000)
assert 25000*v**8/128<F('.05')**2
r=F('.245')
v0=F('.24')
beta=(r/v0)**4-1
V=((r*r+F(4,1250))**4-r**8)/v0**8
s=F('.12')
assert V/20<s*s and (s+beta)**2<F('.043')
def exp_low(x):
    return sum(x**i/factorial(i) for i in range(30))
assert exp_low(F('2.1'))>8 and exp_low(F(12))>100000
assert 100000*F('.144')**2/8-80*F('2.1')>12
assert 100000*F('.075')**2/8>12
print("short TV squared",25000*v**8/128,"risk upper",(s+beta)**2)
