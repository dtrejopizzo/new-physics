from fractions import Fraction as F
from math import factorial
p=F(1,8)
n=50000
m=F(64,7)
assert m+F(6,100)*(m+24)<12
v=(24/(1-p)+12*F(4,100)/p)/n
tail=n*p*F(6,100)**2/(2*(12*F(4,100)+10*F(6,100)/3))
assert sum(tail**i/factorial(i) for i in range(45))>10**7
risk=v/F(9,10)**2+F(1,10**7)
assert risk<F(78,100000)
t=F(1,32)
penalty=12*t*t/(2*(1-26*t/3))
assert (t-penalty)*F(1,2)-t*F(1,10)>F(1,200)
print('tail exponent',tail,'risk below',risk,'classical exponent',n*p*((t-penalty)/2-t/10))
