from fractions import Fraction as F
from math import factorial
assert sum(4*(n+1) for n in range(1800)) == 6483600
assert 7420+5620+1 == 13041
assert 4*F(2801,2)<5612
x=F(2*1400**2,5*97000)
assert sum(x**k/factorial(k) for k in range(22))>2000
assert 3*1800**2 < 4096*7**4 and 4*F(29,4)**2<211
L=F(97,100)*F(999,1000)**2*(1-16*(F(2,990)+F(2,100000)))*F(4,5)*F(899,1000)*F(3,4)
score=L-(1800*211+3000*196+F(17*97001,2))/80000000
assert score>F(482,1000)
assert 450-448>=1 and 1350+448<=1798 and 210*2<449
assert F(1350-450,1800)-2*F(24,100)>F(4,2**448)
print('score lower',score,'chain levels',13041)
