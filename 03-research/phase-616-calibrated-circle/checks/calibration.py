from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(48))
assert F(19,20)**6*F(99,100)**2/2>F(35,100)
failure=0
for n,e,angle in [(2000,F(2,5),F(7,10)),(24000,F(11,100),F(19,100)),(24000,F(11,100),F(19,100))]:
    m=n*3//10
    failure+=tail(F(n,200))+4*tail(m*e**2/8)
    assert 2*e**2 < (F(9,10)*(angle-angle**3/6))**2
assert failure<F(1,1000)
assert F(7,10)+F(19,100)*2<F(3,2)
print('failure < 1/1000, angle < 19/100')
for a,b,c in [(25000,25000,0),(24000,2000,24000),(25000,0,25000)]:
    print('positive,bypass,negative',a,b,c,'information fraction',F(a+c,50000)-F((a-c)**2,50000**2))
