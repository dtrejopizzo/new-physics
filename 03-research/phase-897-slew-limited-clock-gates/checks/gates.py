from fractions import Fraction as F
assert F(3*4000**2,4096) < (11-F(1,4))**4
cost = F(4000*4*11**2+94000*16,10**9)
assert cost == F(344,100000)
assert F(489,1000)-cost == F(48556,100000)
for d in (1,2):
    for j in range(4):
        assert 2+j-d >= 0 and 5398+j-d <= 5400
print('additional score cost',cost,'lower',F(489,1000)-cost)
