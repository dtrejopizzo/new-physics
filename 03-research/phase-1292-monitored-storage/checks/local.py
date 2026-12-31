from fractions import Fraction as F
from math import comb, factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(60))
b=F(3,10000)
assert 4*F(11,10000)<F(1,225)
assert 2*sum(F(abs(d),15)**10 for d in range(-6,6))<b
g=F(95,100)
assert F(999,1000)*F(97,100)*(1-F(72,50000))**10>g
assert 500*sum(comb(10000,k)*11**k*9989**(10000-k) for k in range(3))<10000**10000
stop=F(comb(10000,3),50000**3)
assert stop<F(134,100000)
n=72000
p=tail(n*F(14,100)**2/200)
assert F(2,1000)+4*p<F(6,1000)
assert 2*140**2<199**2
assert g*F(92,100)-4*b-F(14,100)>F(732,1000)
assert F(732,2000)>F(354,1000)+10*b
miss=stop+4*tail(9000*(g*F(38,100)-4*b)**2/128)+p+8*tail(n*F(155,1000)**2*F(85,100)/200)
assert miss<F(1,100)
assert 10000+2*(9000+36000)==100000
print('alias < .0003, false rejection < .006, conditional design miss < .01, runs 100000')
