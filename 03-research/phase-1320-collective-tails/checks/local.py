from fractions import Fraction as F
from math import factorial
from itertools import product
N=96000
r=F(3,10)
D=20
beta=r/8
a=F('.112')
delta=F('.002')
assert delta/D==F(1,10000)
for x in product((-1,1),repeat=3):
    for y in product((-1,1),repeat=3):
        mask=[int(i!=j) for i,j in zip(x,y)]
        corr=F(1,4)*sum(s**mask[0]*t**mask[1]*(s*t)**mask[2]
                        for s,t in product((-1,1),repeat=2))
        assert corr==int(sum(mask) in (0,3))
assert beta==F('.0375')
def exp_lower(x):
    return sum(x**i/factorial(i) for i in range(140))
z=N*((a-beta)**2/2-delta)
assert exp_lower(z)>10**30
assert r*F('.99')/2-delta==F('.1465')
assert exp_lower(N*(F('.1465')-a)**2/2)>10**22
assert F(49,10**9)+F(1,10**22)<F(5,10**8)
print('paired signs and complements: 64 cases')
print('passive exponent',z,'false positive < 1e-30')
print('conditional pointer miss probability < 5e-8')
