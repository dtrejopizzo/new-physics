from fractions import Fraction as F
from math import factorial
def invexp(x):
    return 1/sum(F(x**j,factorial(j)) for j in range(121))
assert 8**3*invexp(21)+3**20*invexp(40)<F(1,10**6)
assert F(55,1000)**2>F(3,1000)
assert F(3465,100000)**2>F(12,10000)
assert F(55,1000)+F(22,7)*F(3465,100000)+F(1,1000)<F(165,1000)
assert 1-4*F(165,1000)**2>F(89,100)
assert 40000*F(16,40000)**2==F(64,10000)
for j in range(4):
    for k in range(4):
        assert sum((-1)**(bin(r & (j^k)).count("1")) for r in range(4))==4*(j==k)
print('binomial bounds, certified contrast, completeness and dephasing identities passed')
