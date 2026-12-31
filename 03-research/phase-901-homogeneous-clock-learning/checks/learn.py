from fractions import Fraction as F
from math import factorial
n=1800
assert 2*n+1<=2**12
assert sum(F(9**k,factorial(k)) for k in range(22))>8000
assert F(613,1000)**2>F(3,8) and 42**2<n
D=F(2,8000)+8*(1/(2*n*F(33,100)**2)+2*F(613,1000)/(F(23,100)**3*n*42))
L=F(97,100)*F(999,1000)*(1-D-F(1,1000))*F(4,5)*F(899,1000)*F(3,4)
score=L-(1800*211+3000*196+F(17*97001,2))/80000000
print('deficit upper',D,'score lower',score)
assert D<F(32,1000)
assert score>F(482,1000)
