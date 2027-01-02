from fractions import Fraction as Q
from itertools import product
for a,b,c,d in product((-1,1),repeat=4):
    det=abs(a*d-b*c)
    assert det in (0,2)
    # C has entries +/- 1/4. Rank one or equal singular values.
    if det==2: assert a*c+b*d==0
for i in range(41):
    p=Q(100+i,200)
    C=lambda n:p**n+(1-p)**n
    r=(2*p-1)**2/(1-(2*p-1)**2)
    assert C(2)-r*(1-C(2))==Q(1,2)
    assert C(3)-r*(1-C(3))==Q(1,4)
    for n,m in product(range(1,13),repeat=2):
        if n+m==2: continue
        h=C(n)*C(m)
        assert h-r*(1-h)<=(Q(1,2) if n+m==3 else Q(1,4))
assert 2750*Q(48,1000)**2>6
assert Q(11000)*Q(48,1000)**2/(2+Q(1,24))**2>6
print('16 weight vertices, 41 splitter settings x 143 local sectors, null exponent > 6')
