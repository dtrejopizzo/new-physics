from fractions import Fraction as F
from math import factorial
def lb(x):
    return sum(x**j/factorial(j) for j in range(110))
assert lb(F(4))>50
assert 197*F(100,99)/F('.98')<204
assert F('.95')*215>=204
p=F('.65')
t=F('.006')
mg=t/(1-t)
assert (1-p)*215*mg<p*F('.75')
assert lb(30000*(t*F('.82')-F('.68')*mg))>4**6*10**7
assert 6+F(256,6)+2<51
assert 8/lb(F(44**2,102))<F(1,10**7)
assert (F(32,100000)+F(1,10**7))**2<F(11,10**8)
assert F(32,100000)**2>F(1,10**7)
assert (96000*p*(F(1,10**5)+F(11,10**8)))**7/factorial(7)+F(1,10**20)+F(1,10**30)<F(1,10**5)
assert lb(2*30000*F('.03')**2)>10**20
assert lb(2*F(3600**2,96000))>10**30
assert 4*(F(4,30000)+16*F('.000095')**2)<F('.00054')
print('endpoint variance 2; leakage coefficient 215; six flags allowed')
print('conditional null tail < 1e-7; nominal rejection < 1e-5')
