from fractions import Fraction as F
from math import factorial
# b <= 1/4 and ||K - K0||_1 <= 0.34 b^(3/2)
assert F(58,100)**2*3>1
assert F(58,100)*F(4,7)<F(34,100)
assert F(11,7)*F(58,100)*F(8,7)<F(11,10)
assert 2*F(11,10)**2<3
assert 4*F(11,7)*F(34,100)<3
assert 2*F(1,4)**2< F(1,5)
assert 2*F(1,2)/F(244,100)<1
assert 1+4*F(1,2)/F(244,100)<2
assert 2*42*F(1415,1000)*F(1,2)/(1-F(708,1000))+8<212
assert F(708,1000)**2>F(1,2) and F(1415,1000)**2>2
assert sum(F(18**j,factorial(j)) for j in range(60))>25000000
# e=1e-8, log(1/(4e))<18, I<3
assert 4*2*2+8+424<500
print("uniform residual per state <= 212 sqrt(e)")
print("at 1/100000000 joint diameter < 1/20")
