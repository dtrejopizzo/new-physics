from fractions import Fraction as F
from math import factorial
q = F(899,1000)
cost = (F(9,10)*(16*F(22,7)**2/3-40)/64+F(1,4*10**8))/q
assert cost < F(45,100)**2
assert q*F(4,5)*F(55,100) > F(39,100)
for x, factor in [(F(2*340**2,6000),1),(F(2*2197**2,9*94000),2)]:
    assert sum(x**k/factorial(k) for k in range(16)) > 1000*factor
score = F(94,100)*F(999,1000)**2*(1-F(64,2001))*F(4,5)*q*F(3,4)
assert score > F(48,100)
print('mean score lower', score)
print('persistent quantum register levels', 2001+4651)
