from fractions import Fraction as F
from math import factorial
def upper(x):
    return 1/sum(x**j/factorial(j) for j in range(48))
assert 23*3072==70656 and 9*768==6912 and 70656+4*6912==98304
risk=4*upper(6912*F(1,10)**2/8)+4*upper(35328*F(1,40)**2/2)
assert risk<F(78,100000)
for x,q,t in [(F(22,100),F(9,10)**4,F(1,10)),(F(4,100),F(9,10),F(1,40))]:
    assert (q*(x-x**3/6))**2>2*t*t
print('risk upper ppm',int(risk*10**6)+1,'information ratio',1+9*F(81,100)/23)
