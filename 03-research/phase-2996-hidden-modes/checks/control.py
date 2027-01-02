from fractions import Fraction as Q
from itertools import product,combinations
for x in product(range(5),repeat=6):
    a=sum(x[i]*x[i+1] for i in (0,2,4))
    b=sum((i*j)**2 for i,j in combinations(x,2))
    assert a*a<=b
    assert sum((x[i]+x[i+1])**2 for i in (0,2,4))<=1+sum(i*i for i in x)+b
eta=Q(97,100)
v=(eta/(2-eta))**2*Q(9802,10000)*Q(98,100)
t=Q(22,100)
assert 2*Q(122,1000)**2<(v*(t-t**3/6))**2
h=Q(99,100)*v*(1-t*t/2)*Q(707,1000)-Q(2,1000)
assert h>Q(579,1000)
assert 2750*Q(31,1000)**2>Q(26,10)
print('15625 pairing tests, angular tolerance .22, mean > .579, miss exponent > 2.6')
