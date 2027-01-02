from fractions import Fraction as F
from itertools import combinations_with_replacement,product
grid=[F(i,8) for i in range(9)]
for e,g in product(grid,repeat=2):
    assert (1-e)*g+(1-e)*(1-g)+6*e/6==1
for a in combinations_with_replacement(grid,4):
    for i in range(4):
        assert sum(a)-a[i]>=a[-2]>=a[-1]*a[-2]
for j in range(101):
    x=F(j,140)
    assert (F(1,16)+x/8>=F(1,14))==(j>=10)
print("81 channel weights, 1980 split trace checks, 101 exponent tests passed")
