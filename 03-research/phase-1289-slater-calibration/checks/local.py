from fractions import Fraction as F
from math import factorial
from itertools import product
for n in range(2,9):
    kept=[d for d in product((-1,0,1),repeat=n) if d[-1] and all((x-d[-1])%3==0 for x in d)]
    assert kept==[(-1,)*n,(1,)*n]
assert 100000*F(1,4000)**2<F(8,100)**2
assert 3*(24000+4000+5000)==99000
V=F(1,5000)+F(16,12000)+F(1,2000)
t=F(165,1000)
x=t*t/(2*V)
assert sum(x**j/factorial(j) for j in range(30))>600
assert 3*t*t<F(75,100)**2*F(382,1000)**2
print('character checks L=2..8, runs 99000, tail exponent',x,'coverage > .99')
