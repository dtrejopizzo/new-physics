from fractions import Fraction as F
from math import factorial
v=F(77952581,320000000)
N=100000
V=(1+4/(500*v*v))**4-1
risk=(V+F('.16'))/50+F('.08')**2
assert risk<F('.024')
def low(x):
    return sum(x**j/factorial(j) for j in range(32))
assert low(F('2.1'))>8 and low(F(12))>100000
x=F('.153')
assert N*x*x/(2*(2+2*x/3))-200*F('2.1')>12
assert N*(F('.995')*v-F('.17'))**2/8>12
assert 27**2*2**6==46656
print("risk upper",risk,"drift denominator",46656)
