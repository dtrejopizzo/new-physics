from fractions import Fraction as Q
from math import factorial
a=Q(9,25)
x=1/(4*a)
assert sum(x**k/factorial(k) for k in range(6))>2
b=Q(11,10)
c0,c1,c2=b-1,b*a-Q(1,2),b*a*a/2-Q(1,24)
assert c2>0 and c1*c1<4*c0*c2 and 2*a*5>1
print("strict multiplier cap", b)
print("limsup normalized success below",(5+b)/10)
print("liminf normalized loss above",(3-b)/10)
