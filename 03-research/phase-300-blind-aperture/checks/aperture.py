from fractions import Fraction as F
from math import factorial
# critical dimensionless duration, rational tanh guard 0, 1/2, 1
def partial(a,n):
 return sum((-1)**j*a**(2*j+1)/((2*j+1)*8**(j+1)) for j in range(n))
for a in (F(0),F(1,2),F(1)):
 lo=sum(partial(x,11) for x in (F(1),a))
 hi=sum(partial(x,10) for x in (F(1),a))
 assert hi-lo<F(1,10**10)
 print(a,lo*10**9//1,hi*10**9//1+1)
# At BT=1/5 full high-pass deficit <= 1/10 by trace or kernel.
assert sum(F(6**i,factorial(i)) for i in range(16))>400
assert F(9,10)*(1-F(1,10)-F(4,400**2))>F(4,5)
