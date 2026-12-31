from fractions import Fraction as F
last=F(1)
for i in range(1001):
    t=F(i,1000)
    A=(1-t*t)/(1+2*t+2*t*t)
    u=1-A
    e=(A+2-2*t)/4
    B=1+u-2*t*t
    px=A/4
    py=(1-2*t+u)/4
    assert min(px,py,1-e)>=0 and 2*px+py==e
    assert B==(1+2*t)**2*A
    assert (1+t)**2*A<=1
    assert e<last
    last=e
    if i==500:
        assert (A,e,(1+t)**2*A)==(F(3,10),F(13,40),F(27,40))
assert last==0
print('1001 rational frontier controls; t=1/2 gives delta/q=13/40 and L^2=27/40')
