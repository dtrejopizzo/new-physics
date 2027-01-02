from fractions import Fraction as F
from itertools import product
from math import prod
u=[(1,0),(F(-1,2),F(1,2)),(F(-1,2),F(-1,2))]
assert all(sum(x[i] for x in u)==0 for i in range(2))
assert [sum(x[i]*x[j] for x in u) for i in range(2) for j in range(2)]==[F(3,2),0,0,F(1,2)]
eta=[F(i,10) for i in range(6,10)]
bits=list(product(range(2),repeat=4))
for t in bits:
 for j in range(3):
    goal=tuple(int(i in (j,3)) for i in range(4))
    avg=0
    for m in bits:
        prob=prod(e if z else 1-e for e,z in zip(eta,m))
        avg+=prob*prod(x*z/e if g else 1-x*z/e for x,z,e,g in zip(t,m,eta,goal))
    assert avg==int(t==goal)
slope=(1-F(213,787))/64-F(48,10**9)*(64+4096)
assert slope>F(1,100)
print('48 string tests passed, slope floor',slope)
