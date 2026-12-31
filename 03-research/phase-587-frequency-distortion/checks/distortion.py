from fractions import Fraction as F
from math import factorial
pi=F(314159,100000)
upper=F(22,7)
b=F(1,10**9)
O=32*10**6
Z=440*10**9
eta=F(39,10**21)
assert 2**37*upper*(1+100*b)+10**9<434*10**9
assert F(101,100)*434*10**9+4*b<Z
assert O*Z*eta<F(55,100)
loss=F(3,100)+200*eta
assert 1-(O*b*F(4238,100))**2/6-loss>F(66,100)
assert 1/(O*b*F(851,10))+loss<F(4,10)
assert F(11,10)/pi+F(31,2000)+F(3,100)<F(4,10)
n=10**18
d=F(6,5)
assert d/(2*pi*n)<F(2,10**19)
assert (d+d-d**3/6)/upper>F(67,100)
assert 190*10**9<2*pi*n/O<2*upper*n/O<200*10**9<2**37*pi
assert F(1,2**65)<eta
assert 2**37*pi*O*F(1,10**18)>13
assert F(13,10)/13<=F(1,10)
p=4000*F(13,100)**2/2
assert 57/sum(p**j/factorial(j) for j in range(90))+2*F(4,40)**16*(1+F(40,15))<F(2,10**12)
print('safe normalized displacement times 10^21',eta*10**21)
print('attack displacement times 10^21 below',200)
