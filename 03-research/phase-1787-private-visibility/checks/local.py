from fractions import Fraction as F
from math import factorial
N,k=100000,250
q=F(31,10000)
x=(N*q-k)**2/(2*N*q)
assert sum(x**j/factorial(j) for j in range(12))>100
for leak in (0,F(1,1000),F(1,100)):
    error=2*q+leak
    print('leak, norm, squared norm',leak,error,error**2)
    assert error**2<F(13951,10**6)
for a,r in ((F(1,2),F(1)),(F(4,5),F(4,5)),(F(9,10),F(3,5))):
    assert r*r==4*a*(1-a)
    for overlap in (F(0),F(3,5),F(1)):
        v=r*overlap
        assert r-v==r*(1-overlap)<=1-v
assert (F(56,1000))**2>q
print('fixed marginal append upper',2*F(56,1000)+4*q)
