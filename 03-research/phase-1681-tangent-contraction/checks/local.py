from fractions import Fraction as F
from math import factorial
lower=sum(F(4**j,factorial(j)) for j in range(6))
assert 8/lower<F(1,2)
print("wedge bound below",8/lower)
for e in map(F,['1/2','1/10','1/1000']):
    prob=e*e
    tangent=1/e
    assert prob*tangent==e and prob*tangent**2==1
    print("rare probability, first, second",prob,prob*tangent,prob*tangent**2)
m=F(0)
budget=0
for j in range(1,257):
    budget+=2*m+1
    m=m/2+1
    assert m<=2 and budget<=5*j
print("normalized 256-step budget below",5*256)
