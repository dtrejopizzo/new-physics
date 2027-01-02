from fractions import Fraction as F
assert F(1415,1000)**2>2
gap=F(3,8)*(F(7,10)*(1-F(22,112)**2/2)-F(5,24))-4*(F(4030,10**6)+F(1415,512000))-F(1,8)
assert gap>F(26,1000)
print("score gap bound",gap)
for r in range(1,101):
    c=[1,-1,0,0]*r
    assert all(c[i]+c[i+1]==c[i+2]-c[i+3]==0 for i in range(0,4*r,4))
    assert F(sum(x*x for x in c),48*(4*r)**3)==F(1,1536*r*r)
print("100 structured kernels")
