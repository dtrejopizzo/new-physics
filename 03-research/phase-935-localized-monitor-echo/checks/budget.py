from fractions import Fraction as F
from math import factorial
for a in (0,1):
    for b in (0,1):
        assert (-1)**(a*b)*(-1)**(a*b)==1
for t in (0,1,2,3,4):
    for x in (-1,1):
        for y in (-1,1):
            assert -1<=x+t<=5 and -1<=y+t<=5 and abs(x-y)<=2
assert 4*5000+4*5000+60000==100000
assert 2*(F(32,40000)+F(1,1000))==F(36,10000)
assert 2*(F(3,1000)+F(24,40000))==F(72,10000)
assert F(1,2)>F(706,1000)**2
assert F(9,80)>F(335,1000)**2
assert (1+4*F(16,100)**2)/16<F(263,1000)**2
def bound(n,k):
    x=n*F(k,1000)**2/2
    return 1/sum(x**j/factorial(j) for j in range(160))
assert 8*bound(5000,74)+bound(20000,100)+bound(60000,42)<F(1,100000)
assert max(bound(5000,72),bound(60000,16))<F(1,2000)
assert bound(20000,92)<F(1,10**36)
print('echo signs, spatial support, biases, trial allocation and risk margins passed')
