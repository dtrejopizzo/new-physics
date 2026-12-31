from fractions import Fraction as F
from math import factorial
from collections import Counter
def lower(x):
    return sum(x**k/factorial(k) for k in range(25))
assert lower(12*F(34,100)**2)>F(882,225)
assert lower(6*F(41,1000)**2)>F(100,99)
assert lower(6*F(74,100)**2)>F(1000,38)
assert 1/(1+882*F(38,1000)**2)>F(43,100)
p=sorted({F(i,n) for n in (6,16) for i in range(n+1)})
assert len(p)==21
for n in (6,16):
    for j in range(n):
        mass=Counter()
        for a,b in zip(p,p[1:]):
            assert b-a>=F(1,48)
            mass[(j+int(n*(a+b)/2))%n]+=b-a
        assert len(mass)==n and set(mass.values())=={F(1,n)}
assert 20*6*F(1415,1000)/50000<F(35,10000)
assert 20*14*F(31,10)/12000>F(1,49)
print('stress risk > .43; 20 intervals; all 22 exposure vectors uniform; switch bounds OK')
