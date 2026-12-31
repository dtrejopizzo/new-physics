from fractions import Fraction as F
from math import factorial as f
for k,b in [(3,364),(5,261)]:
    lower=sum((-1)**j*F(5,2)**(2*j+k)/(f(j)*f(j+k)) for j in range(10))
    assert lower>F(b,1000)
    print(k,lower)
assert sum(F(15**k,f(k)) for k in range(19))>800000
assert F(25,3125)+F(8,800000)==F(801,100000)
assert F(625,2000)-F(3,2)*5*F(22,7)/6000>F(3,10)
assert F(11,14)-F(157,100)**3/16+F(11,7)**5/384<F(57,100)
print('risk below 0.00801')
