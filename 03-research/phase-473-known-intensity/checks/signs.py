from fractions import Fraction as F
from math import factorial
d, b, n = 16384, F(1,10000), 100000
M = 16*d
theta = 4*M
H = 1000*theta**2
assert H%(2*M)==0 and d&(d-1)==0
assert sum(F(6**i,factorial(i)) for i in range(16))>400
eps = F(1,10**6)
assert 4*2*eps < F(3,1000)**2
tail = F(2,9*3)
low = (1-tail)/8-F(3,1000)
high = 6*theta*(F(4*6*theta,H))**2+F(1,400)
assert low-high>F(8,100)
delta = (8*b+b/(1-b)+b*b/(1-b)**2)/d
tv = F(56,100)
assert F(64,9)*8*n*delta < tv**2
print("d theta H",d,theta,H)
print("J lower, upper",low,high)
print("TV upper, risk lower",tv,(1-tv)/2)
