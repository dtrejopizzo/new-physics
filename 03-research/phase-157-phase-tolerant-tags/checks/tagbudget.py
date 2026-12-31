from fractions import Fraction as F
from math import factorial
n=50000
p=F(8,100)
b=F(3,1000)
assert F(27,1000)**2*4<=b
assert (1-F(9,10))*F(4,100)/2<=b
assert max(F(19,100)/4,F(19,100)**2)<F(1,6)
mu=n*p*(F(4,100)+b)/2
e=147*F(6,13)-mu*F(3,5)
assert sum(e**j/factorial(j) for j in range(45))>10**6
v=(24/(1-p)+2*(F(4,100)+b)/p)/n
assert v<F(234,10000)**2
risk=((F(234,10000)+b)/(1-F(292,n)/p))**2+F(1,10**6)
assert risk<F(82,100000)
print('mean bound',mu,'tail exponent',e,'risk below',risk)
