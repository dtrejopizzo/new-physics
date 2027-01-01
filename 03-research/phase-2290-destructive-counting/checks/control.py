from fractions import Fraction as F
from math import comb, factorial
from itertools import product
for i,j in product(range(65),repeat=2):
    if i>=2 and j>=2:
        assert i*j<=2*(comb(i,2)+comb(j,2))
    if i>=2 and j==1:
        assert i<=2*comb(i,2)
def exp_lower(x):
    return sum(x**k/factorial(k) for k in range(24))
for i in range(1,51):
    eta=F(i,100)
    p0=(1-eta)**2
    q=eta**2
    beta=q*q/(4*p0)
    lam=1/(1+beta)
    assert beta<=q*q
    assert lam*(p0+2*eta*(1-eta)+q+beta)==1
    assert (lam*q/2)**2==(lam*p0)*(lam*beta)
N=100000
for eta,known in [(F(1,20),True),(F(4,25),False)]:
    q=eta**2
    power=N*q/20 if known else N*q*q*(F(3,8)-1/(4-q*q))
    assert exp_lower(power)>2000 and exp_lower(N*q/32)>2000
    print('calibrated',known,'efficiency',eta,'log lower',power,'tail exponent',N*q/32)
print('occupations through 64, 50 paired completions and both error budgets pass')
assert F(1,48)-F(1,96)-F(1,384)==F(1,128)
assert F(1,96)-2*F(1,384)==F(1,192)
assert exp_lower(F(1))>F(5,2)
print('positive-factor log and corruption margins pass')
