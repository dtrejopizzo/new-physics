from fractions import Fraction as F
from math import factorial
def low(x):
    return sum(x**i/factorial(i) for i in range(45))
z=2*F(314,100)**2*F(2,5)**2
r=1/low(z)
assert r/(1-r)+F(1,99)<F(6,100)
assert 4*F(3,1000)<F(14,1000)
a=F(49,40)**2
b=F(51,60)**2
# chi-square rate lower bounds by integration
for v in [a,b]:
    rate=250*(v-1)**2/(2*max(v,1))
    print('calibration exponent milli floor',int(rate*1000))
    assert low(rate)>10000
t=F(71,1000)
assert t*49000==3479
for p in [F(66999,10**6),F(77328,10**6)]:
    rate=49000*(t-p)**2/(2*max(t,p))
    print('direct exponent milli floor',int(rate*1000))
    assert low(rate)>240
assert F(1,240)+F(4,10000)+F(1,10000)<F(5,1000)
