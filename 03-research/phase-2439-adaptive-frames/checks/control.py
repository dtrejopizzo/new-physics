from fractions import Fraction as F
from itertools import combinations
assert 5+2*len(list(combinations(range(5),2)))==25
assert 25*F(1,400)==F(1,16)
assert F(25600000,16*400**2)==10
for i in range(1001):
    x=F(i,1000)
    if x<=F(1,4):
        assert x+F(1,16)<=F(3,8)
    if x-F(1,16)<=F(3,8):
        assert x<=F(7,16)
for i in range(1,50):
    s=F(i,100)
    assert 4*s/(8*s+3)>s/(2*s+1)
print("25 coordinates, 1001 elimination margins and 49 exponent tests passed")
