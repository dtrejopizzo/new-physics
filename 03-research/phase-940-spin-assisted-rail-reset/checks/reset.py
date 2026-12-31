from fractions import Fraction as F
from math import factorial
# Spin Pauli twirl on all 16 matrix units of the spin pair.
for i in range(4):
    for j in range(4):
        out=[[0]*4 for _ in range(4)]
        for x in range(4):
            for z in range(4):
                out[i^x][j^x]+=(-1)**bin(z&(i^j)).count('1')
        assert all(out[a][b]==4*(i==j and a==b) for a in range(4) for b in range(4))
def invexp(x):
    return 1/sum(F(x**j,factorial(j)) for j in range(100))
assert 2*invexp(14)+6**4*invexp(20)<F(5,10**6)
def up(x,y):
    assert x*x>=y
    return x
s=up(F(28285,10000),8)
r=up(F(35,1000),F(12,10000))+F(1,1000)+s*(up(F(265,10000),F(7,10000))+F(33,7)*up(F(188,10000),F(35,100000))+F(1,1000))
assert 1-2*r*r>F(72,100)
u=up(F(55,1000),F(3,1000))+F(2,10000)+s*(F(35,1000)+F(2,10000))
assert 1-2*u*u>F(95,100)
print('16 Pauli twirl units, two amplitude budgets and confidence bound passed')
