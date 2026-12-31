from fractions import Fraction as F
from itertools import product

# Pauli reset on each surviving rail independently
for k in range(1,13):
    e=F(1,2**k)
    flip=e/2
    p=2*flip*(1-flip)
    assert 3*e/4<=p<=e and 1-2*p==(1-e)**2
    for j in range(13):
        q=F(j,24)
        assert 2*q<=1<=2*(1-q)
        assert 2*q*F(3,4)+F(1,4)>=F(1,4)
        for a in (F(0),F(1,2),F(1)):
            assert p*(1-a)+(1-p)*a==p+(1-e)**2*a
for k,j,l in product(range(1,21),range(11),range(1,11)):
    eta,r,e=F(1,2**k),F(1,2**j),F(1,2**l)
    d=max(r*r,e)
    terms=[eta**4,eta**2*r**4/d,eta*r**6]
    assert eta**3*r**2<=max(terms)
    assert max(terms)==terms[0 if eta**2*d>=r**4 else 1 if eta>=r*r*d else 2]
print('reset parity identities and 2200 rational regime comparisons OK')
