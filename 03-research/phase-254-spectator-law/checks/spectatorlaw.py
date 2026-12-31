from fractions import Fraction as F
for n in range(101):
    e=F(n,100)
    q=1-e
    a=(1-q*q)/4
    b=q*(1-q)/4
    assert a+b==e*(3-2*e)/4 and a-b==e/4
    assert 0<=a-b<=a+b
    # characteristic determinant of the four by four residual Gram:
    # two invariant pairs with off diagonals of opposite sign.
    for t in (F(-1),F(0),F(1,8),F(1)):
        assert ((a-t)**2-b*b)**2 == ((a+b-t)*(a-b-t))**2
    assert 4*a<=min(1,2*e)
    assert (b>0)==(0<e<1)
assert F(1,2)*(3-2*F(1,2))==1
print('101 noise levels; 404 polynomial checks; endpoints and strict interior gap')
