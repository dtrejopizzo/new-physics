from fractions import Fraction as F
from itertools import product, combinations
for m in range(1,8):
    bits=list(product((0,1),repeat=m))
    for k in range(m+1):
        for subset in combinations(range(m),k):
            moment=sum((-1)**sum(x) for x in bits if all(x[j] for j in subset))
            assert moment==((-1)**m if k==m else 0)
    print(m,'first signal',m+1,'exact saturation',m+2)
g=512
e=F(1,1024)
assert 2*F(9,16)*(1/F(3*g**3)+1/F(6*g**2)) < e**2
for r in (F(0),F(1,2)):
    q=(1+r)/4
    f=q*q*(1-24*e)**2/(q+8*e)
    assert f>F(9,10)*q
    print('r',r,'pair',q*r**4,'guarded four lower',f,'full',q)
