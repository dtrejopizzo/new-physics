from fractions import Fraction as F
assert 6*36<15**2
assert F(3,8)*(F(7,10)*(1-F(22,112)**2/2)-F(5,24))-F(60,5000)>F(1,8)+F(1,25)
assert F(9,1000)<F(1,4)
for d in range(1,102,2):
    assert all(abs(d-2*j)>=1 for j in range(d+1))
print("overlap, test margin and neighbor bound OK; 51 odd orders")
