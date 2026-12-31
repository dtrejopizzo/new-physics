from fractions import Fraction as F
t=F(199,200)
assert t*t==F(990025,10**6)
cost=4*400000*F(32,300)**16
print('risk surcharge picounits rounded up',-(-10**12*cost.numerator//cost.denominator))
assert cost<F(1,10**8)
assert F(858,10**6)+cost<F(859,10**6)
assert F(870,10**6)-cost>F(869,10**6)
