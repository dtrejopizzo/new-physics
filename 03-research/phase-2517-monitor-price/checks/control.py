from fractions import Fraction as F
from itertools import product
for k,c in product(range(10,61),range(1,6)):
    e=F(1,k)
    n=k**30
    p,l=e**2,c*e**3
    assert n*e**4*(p*l**4)**2==c**8*e**2
    assert n*e**8==k**22
    assert n*e**8*(p*l**3)**2==c**6
    assert (p*l*l)**3==c**6*e**24
grades={i+j+2*k for i,j,k in product(range(-8,9),range(-1,2),range(-1,2))}
assert grades==set(range(-11,12))
print('255 scale checks and 23 joint Fourier grades OK')
