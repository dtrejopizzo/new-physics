from fractions import Fraction as F
base=F(1441,10**6)-(F(22,7)/502)**2
limit=F(1604,10**6)
for u in (6160,6180):
    x=F(u,10**6)**2/2
    lo,hi=1-x,1-x+x*x/2
    low=base+2-(2-F(164060202,10**12))*hi
    high=base+2-(2-F(164060204,10**12))*lo
    assert (high<limit if u==6160 else low>limit)
    print(u,'microrad, additive bound times 10^12 between',low*10**12//1,high*10**12//1+1)
    if u==6160:
        assert high+4*F(4,10**8)<limit
