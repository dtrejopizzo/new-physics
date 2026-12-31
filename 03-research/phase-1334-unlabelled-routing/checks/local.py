from fractions import Fraction as F
from math import factorial
def lb(x):
    return sum(x**j/factorial(j) for j in range(110))
N=96000
assert F('.01')+F(24,124)+F('.10')<F(1,3)
assert 197*F(3,2)<296
assert F('.32')/F('.0025')==128
assert 2*F('.7072')**2>1 and F('.5')+F('.7072')/4<F('.68')
t=F('.0054')
mg=t/(1-t)
assert F('.30')*296*mg<F('.49')
assert F('.30')*128*mg<F('.21')
assert lb(26000*(t*F('.82')-F('.68')*mg))>10**8
assert lb(2*26000*F('.03')**2)>10**19
assert lb(2*F(2800**2,N))>10**30
assert F(50**2,2*(6+F(256,6)))>25
assert 4/lb(F(25))<F(1,100000)**2
assert 4/lb(F(48))<F(1,100000)**2
assert N*(F(1,100000)+F(1,10**7))**2+F(1,10**19)+F(1,10**30)<F(1,100000)
assert F(1,10**7)+3*F(22,7)/100000<F('.000095')
assert 4*(F(4,26000)+(4*F('.000095'))**2)<F('.00062')
print('assignment error < 1/3; leakage coefficients 296,128')
print('null < 1e-8; nominal rejection < 1e-5; chord risk < .00062')
