from fractions import Fraction as F
from math import factorial

# Thermal mirror amplitude, LAP1. pi < 22/7.
p = F(22,7)
b = F(488,1000)
assert F(99,100)*(1-(2*p/100)**2/6)*(F(1,2)-8*p/64**2)>b
# One half of 1/sqrt(2)
lo, hi = F(35355,100000), F(35356,100000)
assert lo**2 < F(1,8) < hi**2
ideal = b*b + lo*(F(1,4)+4*b**4)
alt = F(999,1000)**4*ideal - F(2,1000)
null = hi + F(2,1000)
threshold = F(38,100)
runs = 20000
assert runs*(2+2+1)==100000
assert alt>threshold>null
for name, gap in [('null',threshold-null),('alternative',alt-threshold)]:
    x = runs*gap**2/2
    print(name,'exponent lower in millionths',int(x*10**6))
    assert sum(x**k/factorial(k) for k in range(41))>200
print('score bounds in millionths',int(null*10**6),int(alt*10**6))
print('both one-sided errors < 1/200')
