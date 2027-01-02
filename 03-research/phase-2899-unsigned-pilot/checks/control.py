from fractions import Fraction as F
from itertools import product
from math import factorial
B=F('.52')
for z in product((-1,0,1),repeat=4):
 g=F(z[0]-z[1]-z[2]+z[3],4)
 a=F(sum(map(abs,z)),4)
 assert abs(g)<=a
print('deterministic pilot tables',3**4)
s=F('.707106')
assert 2*s*s<1
m=F('.8')**2*(s-B)
print('alternative contrast above',m)
for gap in [F('.06'),m-F('.06')]:
 x=20000*gap**2/(2+B)**2
 assert sum(x**j/factorial(j) for j in range(40))>50000
 print('one-sided error below 1/50000, exponent above',int(x*1000),'/1000')
visibility=F('.01')**2+F('.99')**2
gap=F('.64')*(visibility*s-B)-F('.06')
assert gap>0
x=20000*gap**2/(2+B)**2
assert sum(x**j/factorial(j) for j in range(40))>3000
print('p=.01 miss below 1/3000')
