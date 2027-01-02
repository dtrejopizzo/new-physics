from fractions import Fraction as F
from math import comb
for m in range(1,31):
    for i in range(21):
        y=F(i,20)
        total=sum(comb(m,j)*y**j*(1-y)**(m-j)*y*(m+1)/(j+1) for j in range(m+1))
        assert total==1-(1-y)**(m+1)
for i in range(1,50):
    s=F(i,100)
    q=4*s/(8*s+3)
    assert s/(2*s+1)<q<F(1,2)
assert (F(7,5)-F(30,100)-F(35,100))/4>F(18,100)
assert F(1,16)+F(1,14)/8==F(1,14)
print("630 binomial identities, 49 exponent inequalities, transfer floor and crossover passed")
