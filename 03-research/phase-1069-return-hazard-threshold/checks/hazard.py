from fractions import Fraction as F
from math import comb
# One sacrificial electron: first failure stops. Both schedules decay.
survive=[F(1),F(1)]
for j in range(1,501):
    for i in (0,1):
        survive[i]*=1-F(1,(j+1)**(i+1))
    assert survive==[F(1,j+1),F(j+2,2*(j+1))]
print('500 attempts',*survive)
# At most B losses on a path reaching step m, constant hazard 1/4
for B in range(1,8):
    for m in range(1,40):
        tail=sum(comb(m-1,k)*F(1,4)**k*F(3,4)**(m-1-k) for k in range(min(m,B)))
        assert m*tail/4<=B
assert 1-F(17,20)-2*F(1,40)-F(1,100)-F(1,25)==F(1,20)
print('thermal residual',F(1,20))
