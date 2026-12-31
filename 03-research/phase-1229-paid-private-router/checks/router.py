"""Finite routing and statistical margins, standard library only."""
from fractions import Fraction as F
from itertools import product
from math import factorial
layers=[list(range(t%2,9,2)) for t in range(10)]
assert sum(map(len,layers))==45
for bits in product(range(2),repeat=10):
    x=list(bits)
    for layer in layers:
        for i in layer:
            if x[i]>x[i+1]:
                x[i],x[i+1]=x[i+1],x[i]
    assert x==sorted(bits)
print('1024 binary strings sorted in 10 layers with 45 cells')
budget=F(1,2000)+2*(2*F(5,1000)+110*F(1,100)**2/4)
assert budget==F(26,1000)
cut=F(241,1000)
assert min(cut-F(1,5)-budget,F(3,10)*F(94,100)-budget-cut)>=F(15,1000)
assert F(98,100)**3>F(94,100)
assert 90000*F(15,1000)**2/2>10
assert sum(F(10**j,factorial(j)) for j in range(16))>10000
assert max(F(50,35**2),F(3,12**2))+F(1,10000)<F(1,20)
assert 45*F(1,400)**2<F(3,10000)
print('10000 calibration plus 90000 witness launches. Drift budget',budget)
