from fractions import Fraction as F
from math import comb
# Constant mass action 1 and D=1, units of the sharp cold coefficient.
# The series remainder relative to cold compliance is q^n/(1-q).
for temp in (F(1,100),F(1,10),F(1),F(10)):
    q=1-1/(4*(1+8*temp))
    n=1
    while q**n*10**6>1-q:
        n*=2
    assert q**n/(1-q)<=F(1,10**6)
    print(temp,n)
# Polynomial approximation positivity coefficients and upper domination.
from math import factorial
for m in (2,4,8,16,32):
    for j in range(0,m+1,2):
        assert F(comb(m,j),m**j)<=F(1,factorial(j))
print('five even polynomial fixtures passed')
