from fractions import Fraction as F
from math import factorial
q=F(4,5)
p=F(7,10)
t=F(12,1000)
c=F(142,1000)
L=F(103,100)
r=F(236,100)
lo=1-2*t
hi=1/lo
a=F(24,25)
b=F(3,8)
assert q*b+1-q==F(1,2)
# setting-specific bounds with width r
assert a<lo and q*(lo-a)>=(1-q)*t*L*r
assert 1/a>hi
# Reciprocal change on nonvacuum, worst conditional score.
cost=max(1/a-lo,1/b-1)
assert cost==F(5,3)
size=p*(t*(c-F(2,15))-L*t*t*F(51,100)/2)
miss=p*(t*(F(464,3000)-c)-L*t*t*F(85,100)/2-t*L*r*F(1,1000))-cost*F(7,10**6)
for x in [size,miss]:
 assert x>0 and sum((100000*x)**i/factorial(i) for i in range(18))>20
 print('Exponent',100000*x)
