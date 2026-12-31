"""Exact population, capture and concentration checks."""
from fractions import Fraction as Q
from math import factorial
r,e=Q(1,2),Q(4,5)
f=e**2*(1+r)**2/(2*(1+r*r))
assert f==Q(72,125) and 2*r/(1+r*r)==Q(4,5)
eps=Q(16,1000**2)
delta=4*e*eps/(1-eps)
assert delta<Q(1,19000) and e/(1-eps)<1
d=Q(538,1000)
for gap in (d-Q(1,2),f-delta-d):
    x=2*10000*gap**2/Q(3,2)**2
    assert gap>0 and sum(x**j/factorial(j) for j in range(30))>100000
print("ideal unconditional Bell fidelity",f)
print("sea distance upper",delta)
print("each conditional error below 1/100000")
