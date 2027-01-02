from fractions import Fraction as F
m=F(357,10**8)
for q in (1,2):
    e=F(5,10**12)*q*q
    assert 8*e<F(314,100)*q*q*m*m
    print("one line minimum sector",q,"sufficient budget",e)
assert 4*m*(1-m)<F(67,4679168)
