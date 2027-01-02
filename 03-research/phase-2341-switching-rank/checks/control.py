from fractions import Fraction as F
assert 409+5*(9+F(1415,1000)*409)<4000
assert 8*24*(4+40320*4**8)<10**24
gap=F(3,8)*(F(7,10)*(1-F(22,112)**2/2)-F(5,24))-(2+F(5,24))*F(8002,10**6)-F(1,8)
assert gap>F(36,1000)
for r in range(2,102):
    for b in range(1,101):
        g=(b+r//2-1)//(r//2)
        assert (g-1)*(r//2)<b<=g*(r//2) and g*r<=r+3*b
print("10000 schedules; witness margin",gap)
