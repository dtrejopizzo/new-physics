from fractions import Fraction as F
from itertools import product
for a,b,c,d in product(range(2),repeat=4):
    x,y=a+b,c+d
    assert 2*(a*b-c*d)==(x-y)*(x+y-1)
    if x+y==2:
        assert 2*(a*b-c*d)==x-y
for A,c in product(range(1,101),range(1,11)):
    l=F(1,8*(A+c))
    assert (A+F(c,2))*l<=F(1,8)
    assert F(1,2)-F(1,8)-F(1,8)==F(1,4)
assert F(79,100)-2*F(1,10)==F(59,100)
print("16 occupation identities, 1000 terminal margins and contrast floor passed")
