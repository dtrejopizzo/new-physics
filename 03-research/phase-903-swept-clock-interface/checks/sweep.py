from fractions import Fraction as F
from math import factorial
L=13041
assert 1+2+4+4+8==19
b=4*L+4*(L-1)+1
assert b==104325
n=1800
assert sum(F(9**k,factorial(k)) for k in range(22))>8000
assert F(613,1000)**2>F(3,8) and 42**2<n
D=F(2,8000)+8*(1/(2*n*F(33,100)**2)+2*F(613,1000)/(F(23,100)**3*n*42))
base=F(97,100)*F(999,1000)*(1-D-F(1,1000))*F(4,5)*F(899,1000)*F(3,4)
cost=1800*211+16*97001//2+b*(3000*196+F(97001,2))
score=base-cost/(3*10**12)
assert score>F(48,100)
print('idle multiplier',b,'score lower',score)
