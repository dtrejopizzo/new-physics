from fractions import Fraction as F
from math import factorial
from itertools import product
states=list(product(range(2),repeat=2))
assert [(a,b) for a in states for b in states if tuple((x-y)%4 for x,y in zip(a,b))==(1,3)]==[((1,0),(0,1))]
for a,b in product([1,1j,-1,-1j],repeat=2):
    z=a*b.conjugate()
    assert z==a.real*b.real+a.imag*b.imag+1j*(a.imag*b.real-a.real*b.imag)
def upper(x):
    return 1/sum(x**j/factorial(j) for j in range(48))
risk=4*upper(24000*F(6,100)**2/8)+4*upper(2000*F(1,10)**2/2)
assert risk<F(264,10**6)
for x,q,t in [(F(132,1000),F(648,1000),F(6,100)),(F(16,100),F(9,10),F(1,10))]:
    assert (q*(x-x**3/6))**2>2*t*t
print('pair transfer controls OK, joint risk upper ppm',int(risk*10**6)+1)
