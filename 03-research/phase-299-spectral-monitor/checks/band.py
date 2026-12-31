from fractions import Fraction as F
from math import factorial
def lower(x,n):return sum(x**i/factorial(i) for i in range(n+1))
assert lower(F(4),8)>50
tail=F(5,8)*F(9,20)/50
assert 5*tail<F(1,16)
# Difference after clearing 1+x^2: 1/16+x(x-1)^2/4
assert [F(5,8)*F(9,10)-F(1,2),F(1,4),-F(1,2),F(1,4)]==[F(1,16),F(1,4),-F(1,2),F(1,4)]
t=F(12,1000)
L=F(103,100)
p=F(7,10)
c=F(142,1000)
assert t*L*F(236,100)<F(3,100)
assert 1-2*t-F(96,100)>F(3,400)
b0=p*(t*(c-F(2,15))-L*t*t*F(51,100)/2)
exponent=100000*b0-F(6,4)
assert lower(exponent,16)>20
print('Tail allowance',tail,'size exponent',exponent)
