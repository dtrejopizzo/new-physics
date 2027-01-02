from fractions import Fraction as F
k=36
r2=4/F(314,100)*F(9,16)**k
upper=(32*k*F(6,10**9)+F(4*k*k+2,8*k)*r2)/2
assert upper<F(357,10**8)
assert 4*upper*(1-upper)<F(67,4679168)
print("even one-line upper",upper)
