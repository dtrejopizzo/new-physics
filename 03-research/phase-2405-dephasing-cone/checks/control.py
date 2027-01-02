from fractions import Fraction as F
from math import factorial
def bounds(x):
    s=sum(x**k/factorial(k) for k in range(70))
    return s,s+x**70/factorial(70)/(1-x/71)
assert F('.0035')+49728*F('0.00000005')<F('.0064')
_,e=bounds(F(1,2))
s=(e-1/e)/2
assert 512-4*F(22,7)*70*s>50
q=1/bounds(F('16.8'))[0]+1/bounds(F(50))[0]
assert 15000*q<F('.001')
assert 2/bounds(F(1,4))[1]-1>F('.55')
for D in range(4,1026,2):
    assert F(D,4)+1<=F(D,2)
print('opposite phase TV upper per trial in billionths',-(-10**9*q//1))
print('slow score error < .0064 at 5e-8; minimax risk > .999 at .12')
