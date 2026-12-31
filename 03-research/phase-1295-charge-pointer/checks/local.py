from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(60))
assert [(q,r) for q in range(-3,4) for r in range(-3,4) if (q-r-6)%13==0]==[(3,-3)]
assert F(999,1000)*(1-18*F(1,20)**2)>F(95,100)
assert 4*tail(82000*F(8,100)**2/72)<F(3,1000)
assert 2*80**2<114**2 and 2*160**2<227**2
miss=4*tail(9000*(F(95,100)*F(38,100)-F(4,100))**2/128)
miss+=16*tail(82000*F(85,100)*F(1,10)**2/72)
assert miss<F(1,100) and 437-110-140>144
assert 2*(9000+41000)==100000
print('7 storage labels, 13 outcomes, false rejection < .003, design miss < .01')
