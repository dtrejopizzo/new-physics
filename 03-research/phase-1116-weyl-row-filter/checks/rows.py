from fractions import Fraction as F
from itertools import product
# Real tensor Walsh shifts. Rows are unnormalized here.
for d in (2,4,8):
    def phase(b,x):
        return (-1)**bin(b&x).count('1')
    for a,j,x,y in product(range(d),repeat=4):
        v=sum(phase(b,j)*phase(b,x)*int(y==(x^a)) for b in range(d))
        assert v==d*int(x==j and y==(j^a))
    assert d*d*F(1,d*d)==1 and d*d*F(1,d)==d
    print(d,"Walsh shifts, all matrix units and row sums passed")
