from fractions import Fraction as F
m=4*F(28,10**7)/F(314,100)
assert m<F(357,10**8)
assert 4*m*(1-m)<F(67,4679168)
print("nonvacuum upper",m,"overlap deficit upper",4*m*(1-m))
