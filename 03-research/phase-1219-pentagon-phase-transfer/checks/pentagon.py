"""Integer Gaussian pairs and rational margins. No fitted inputs."""
from fractions import Fraction as F
from itertools import combinations
from math import factorial

c = [(0,0),(1,0),(0,1),(0,-1),(-1,0)]
def entry(j,k):
    return c[(k-j)%5]
def product(a,b):
    x,y=a
    u,v=b
    return x*u+y*v,y*u-x*v
def diff2(a,b):
    return sum((x-y)**2 for x,y in zip(a,b))
for j in range(5):
    for k in range(5):
        gram = [product(entry(j,l),entry(k,l)) for l in range(5)]
        assert tuple(map(sum,zip(*gram))) == (5*(j==k)-1,0)
for j,k in combinations(range(5),2):
    assert sorted(diff2(entry(j,l),entry(k,l)) for l in range(5))==[1,1,2,2,4]
print('25 Gram entries and 50 squared differences exact')
assert F(141,100)**2 < 2 and F(71,100)**2 > F(1,2)
assert F(171,100) < 16*F(327,1000)**2
assert F(341,327)>F(104,100)
d=F(57,10000)
margin=F(7,1000)*F(97,100)**3-F(1,2000)
exponent=100000*d*d/(1+4*d/3)
assert margin>d and exponent>3 and sum(F(3**k,factorial(k)) for k in range(9))>20
print('margin lower bound',margin,'exponent lower bound',exponent)
