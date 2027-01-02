from fractions import Fraction as F
pi=F(314,100)
m=F(357,10**8)
assert 9*F(1,10**8)**2*(m+2)<16*pi*m**3
assert 18*F(59,10**7)**2<16*pi*m*m
assert 4*m*(1-m)<F(67,4679168)
print("qubit sufficient budgets",F(1,10**8),F(59,10**7))
