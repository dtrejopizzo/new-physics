from fractions import Fraction as F
from math import prod, comb
for k in range(1,17):
    x=[0]+[4**j for j in range(k+1)]
    w=[F(1,prod(t-u for u in x if t!=u)) for t in x]
    z=sum(map(abs,w))
    for j in range(k+1):
        assert sum(v*comb(t,j) for v,t in zip(w,x))==0
    mean=sum(abs(v)*t for v,t in zip(w,x))/z
    assert mean<6
    print(k,x[-1], 'moments exact, mean < 6')
