"""Rational recurrence and analytic example at P=log(2)."""
from fractions import Fraction as F
c=F(1,96)
B=F(7,8)*c
a=B+c/2
assert a==F(11,8)*c and B==a-c/2== (a+F(3,8)*c)/2
for r in (1,2):
    q=F(1,2**r)
    single=r*(a-r*B)
    assert abs(single)==c*(1-q)
    reset=F(0)
    for j in range(1,101):
        reset=q*reset+single
        assert reset==(-1)**(r+1)*c*(1-q**j)
    print('rate',r,'residual fraction at cycle 4',1-q**4)
    assert c*(1+q)>c
assert F(16,9)<2
print('threshold',F(1,32)*F(8,7),'periodic to fresh ratio',B/(F(3,2)*c))
