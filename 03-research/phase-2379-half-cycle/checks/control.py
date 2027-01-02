from fractions import Fraction as F
from math import factorial
v=F(77952581,320000000)
m=125
N=200*4*m
S=(1+(4/v**2-1)/m)**4
loss=F('.16')**2/2
risk=(S-(1-loss)**2)/200+loss**2
assert risk<F('.024')
assert F('.179')**2>F(4,m)
assert v>F('.241')
assert N*F('.031')**2/8>12
assert sum(F(12**i,factorial(i)) for i in range(32))>100000
print("copies",N,"risk upper",risk)
