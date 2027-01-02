from fractions import Fraction as F
from itertools import product
from math import comb
# Exact spectral support of each graph row on capture of A,B
for d in (3,5,7):
    s=d-1
    for eta in (F(1,10),F(4,5),F(1)):
        mass=F(0)
        for bits in product((0,1),repeat=2*d):
            # first s slots change, last slot is spectator
            if all(bits[:2*s+1]):
                r=sum(bits)
                mass+=eta**r*(1-eta)**(2*d-r)
        assert mass==eta**(2*s+1)
        w=eta**2/2
        assert mass/2**s==w**s*eta
    print('slots',d,'selected row exposure power',2*s+1)
p=F(3,4)
for a,b,target in [(2*p-1,1-2*p,(0,5)),(2*p*(1-p),2*p*(1-p),(4,0))]:
    assert (4*bool(a+b),5*bool(a-b))==target
print('triangle 01,02 minimum electron counts',5,4)
