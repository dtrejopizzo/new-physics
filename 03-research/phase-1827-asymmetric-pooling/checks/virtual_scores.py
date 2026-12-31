"""Rational center mass and perturbation certificate."""
from fractions import Fraction as F
from itertools import product
from math import prod

p=F(13,20)
q=1-p
eta=F(4,5)
bits=list(product(range(2),repeat=4))
words=[(1,1,0,0),(0,0,1,1)]
def prob(w,v,t):
    # A doubly occupied splitter has exactly one kept particle before loss.
    a=[eta*(1 if i*j else p*i+q*j) for i,j in zip(w,v)]
    return prod(x if b else 1-x for b,x in zip(t,a))
masses=[sum(prob(w,v,t) for w,v in product(words,repeat=2))/4 for t in bits]
assert sum(masses)==1
d=p**4+q**4
a=(p*p-q*q)*p*p/d
b=-(p*p-q*q)*q*q/d
assert p*p*(1-a)==q*q*(1-b)
assert a*a+b*b==(p*p-q*q)**2/d
delta=F(1,1000)
mu=min(masses)-4*delta
print('minimum center mass',min(masses),'perturbed floor',mu)
print('virtual coefficients',a,b,'normalized bound',(a*a+b*b)/2)
assert mu>F(1,400)
assert a*a+b*b<F(49,100)
error=4*delta*(abs(1-a)+abs(1-b))
assert error<F(1,100)
bound=(eta*F(7,10)+20*F(1,100))**2/(2*eta**2)
assert bound<F(5,9)
print('residual trace bound',error,'robust normalized bound',bound)
