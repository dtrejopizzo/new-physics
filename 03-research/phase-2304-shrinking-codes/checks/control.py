from fractions import Fraction as F
from itertools import product
assert 3-F(30,16)-F(4,3)+F(1,16)==-F(7,48)
assert 1-F(16,31)*F(5,6)==F(53,93)
assert F(48,31)-6*F(53,93)<-1
a=1
while a<10000:
    b=5*a//6
    for k in range(a,5*a//4+1):
        assert 2*k-3<=3*b and 6*b<=5*k
    a=5*a//4+1
for seq in product(range(-2,3),repeat=5):
    u=(0,)+seq+(0,)
    assert sum((x-y)**2 for x,y in zip(u,u[1:]))==sum(y*(2*y-x-z) for x,y,z in zip(u,u[1:],u[2:]))
print('3125 summation identities, gain groups and exponent checks')
