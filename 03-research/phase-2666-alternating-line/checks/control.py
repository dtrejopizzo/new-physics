"""Exact endpoint and information margins, scaled by c."""
from fractions import Fraction as F
plus=F(17,8)
minus=F(7,8)
a=plus+F(3,2)
c=F(1,96)
assert plus*c<F(1,32)
for r in (1,2):
    q=F(1,2**r)
    assert abs(r*(a-r*plus))==1+q
    y=0
    for j in range(1,81):
        y=(1+q)*(1-F(1,2)**j)-q*y
        assert 0<=y<=1
        if j>=8:assert y>F(99,100)
eps=F(1,100)
assert 2*F(1,400)<=eps
low=F(99,100)*plus-eps
high=minus+eps
ratio=low**2*(1-eps)/(high**2*(1+eps))
assert ratio>5 and 8+2*49996==100000
print('boundary ratio',plus**2/minus**2)
print('conservative Fisher ratio exceeds 5:',ratio)
