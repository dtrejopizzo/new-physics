from fractions import Fraction as F
from math import factorial
for J in range(25):
    for m in range(-J,J+1):
        for y in range(max(-J,m-6),min(J,m+6)+1):
            d=(m-y+6)%13-6
            assert (y+d+J)%(2*J+1)-J==m
    assert len({m%13 for m in range(-min(J,6),min(J,6)+1)})==min(2*J+1,13)
p=25000*F(1,20)**7/factorial(7)
assert p<F(4,10**9)
assert F('3.927')+400000*p<F('3.929')
print('finite boundary checks J=0..24, r=6')
print('bad pause union bound',p,'risk constant upper',F('3.927')+400000*p)
