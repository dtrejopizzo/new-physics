from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(60))
for L in range(3,9):
    assert [d for d in range(-2*L,2*L+1) if (d-2*L)%(4*L+1)==0]==[2*L]
n=79000
a=F(13,100)
g=F(95,100)
p=tail(n*a*a/200)
assert 4*p<F(6,1000)
assert 5*p+8*tail(5000*g*g/256)<F(7,1000)
assert g*g>2*F(67,100)**2 and 2*a*a<F(184,1000)**2
assert F(184,540)<F(341,1000)
assert 3*g*g>4*F(82,100)**2
assert 8*tail(5000*g*g/512)+p+8*tail(n*F(15,100)**2*F(85,100)/200)<F(1,100)
assert 4*(5000+19750)==99000
print('coverage > .994, stable unit-coherence power > .99, runs 99000')
