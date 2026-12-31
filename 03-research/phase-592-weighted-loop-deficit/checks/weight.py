from fractions import Fraction as F
# 4/sqrt(17)<971/1000 from the polar rotation
assert 16*1000**2<17*971**2
# normalized trace domination parameter 5 / rare mass
loss=(2-2*F(971,1000))/(6*5)
assert loss>F(19,10000)
weight=6*F(1,4)**3/3
assert weight==F(1,32)
assert weight*loss>F(59,10**6)
print('integrated lower bound exceeds 59 millionths times sector mass')
