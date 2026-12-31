from fractions import Fraction as F
from math import factorial
q = F(899,1000)
n = 4000
r = F(66,100)
assert (F(6,10)-2*F(55,100000))/F(9,10) > r
assert 6000*F(4,5)*q-n > 315
assert (3-r*r+F(1,n))/(2*r) < 2
for x, limit in [(F(2*315**2,6000),1000),(n*F(8,100)**2/2,100000),(F(2*2197**2,9*94000),2000)]:
    assert sum(x**k/factorial(k) for k in range(21)) > limit
coherence = 1-16*(F(2,2320)+F(1,100000))
score = F(94,100)*F(999,1000)**2*coherence*F(4,5)*q*F(3,4)*(1-F(94000,2*2000**2))-F(6000*3*n,64*20000**2)
assert score > F(489,1000)
print('coherence lower', coherence, 'score lower', score)
print('memory levels',4001+5401)
