from fractions import Fraction as F
from math import factorial
for d in range(2,19):
    for r in range((d+1)//2,d):
        # Projector on the normalized correlated vector in its diagonal subspace.
        assert sum(F(1,r)**2 for _ in range(r))==F(1,r)
        for weight in (F(1),F(1,3),F(1,100)):
            p=weight*sum(F(1,r)*F(1,d*r) for _ in range(r))
            assert p*d*r==weight
def invexp(x):
    return 1/sum(F(x**j,factorial(j)) for j in range(121))
assert 512*invexp(21)+3**20*invexp(40)<F(1,10**6)
assert F(55,1000)**2>F(3,1000)
assert F(98,1000)**2>8*F(12,10000)
assert 1-2*F(153,1000)**2>F(953,1000)
print('single projection equality controls and audit margins passed')
