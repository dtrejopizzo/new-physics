from fractions import Fraction as F
from itertools import product
for n,s in product([F(i,16) for i in range(1,16)], [F(i,32) for i in range(1,23)]):
    p,q=(1-n)/2,n*(F(1,2)+s*s)
    c2=n*(1-n)*s*s
    w=p+q
    assert p*q>=c2 and w<=1
    assert p+q+(1-n)/2+n*(F(1,2)-s*s)==1
    J=4*c2/w
    assert 4*c2<=J<=8*c2
    assert (p+q)*(4*c2/w**2)==J
assert 1-F(1,8)**2/2>F(99,100)
assert F(4)*3*2/4*2==12
print('330 rational occupation and overlap checks passed')
print('sinc envelope > 99/100, two-arm risk constant 12')
