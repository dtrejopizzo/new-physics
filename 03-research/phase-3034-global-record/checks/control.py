from fractions import Fraction as F
# Midpoint values integrate the piecewise-linear lost testing profile exactly.
for power in (1,4,10,20,40):
    e=F(1,2**power)
    gap=e*e/8
    b=(F(0),e,2-e/2)
    assert sum(w*x for w,x in zip((F(1,4),F(1,4),F(1,2)),b))==1
    assert ((e/2)**2+(e/2)**2)/4==gap
    def profile(y):
        return (max(0,y)+max(0,y-e))/4-max(0,y-e/2)/2
    assert profile(e)==0 and profile(e/2)==e/8
    assert 2*sum(profile(x)*e/2 for x in (e/4,3*e/4))==gap
    # D loss = e log(2)/4; squared ratio divided by log(2)^2.
    assert (e/4)**2/gap==F(1,2)
    print(power,gap,(e/4)**2/gap)
