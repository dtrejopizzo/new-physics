from fractions import Fraction as F
for w in (12, 16, 32, 5000, 10000, 100000):
    m=(w**4-1).bit_length()
    assert 2**(m-1)<w**4<=2**m
    eps=F(4,4**m)
    assert eps<=F(4,w**8)
    assert 2*(12+48*w)*eps*w*w<1
    print(w,m,F(16*m,w))
assert 2*(12+48*12)*4<12**6
assert F(3,8)*(F(7,10)*(1-F(22,112)**2/2)-F(5,24))-F(64,5000)>F(1,8)+F(1,25)
