from fractions import Fraction as F
from math import factorial
q = F(899,1000)
for x in (F(25,2),F(2*160**2,6000)):
    assert sum(x**k/factorial(k) for k in range(14)) > 1000
assert F(4,5)*q*F(999,1000)**2*(F(55,100)-F(8,200)/q) > F(36,100)
assert F(1,10)/(6*256*49*48**2) < F(1,10**9)
edge = F(12000,4*10**9)/q
load = F(6000**2,256*20000**2)
read = 1-F(94000,2*2000**2)
score = F(94,100)*F(999,1000)**2*(1-F(64,2001))*F(4,5)*q*F(3,4)*read-load-edge
assert score > F(48,100)
print('mean lower', score)
print('response duration coefficient of pi', 8*39999)
