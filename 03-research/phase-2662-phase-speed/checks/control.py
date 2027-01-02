"""Exact finite phase designs and a calibration allocation check."""
from fractions import Fraction as F
from itertools import product

# x_i on a unit interval. Each increment is bounded by its interval length.
x=[F(i,5) for i in range(6)]
for weight in ([1,1,1,1,1,1],[1,-3,2,0,1,2]):
    B=[[weight[i]*weight[j]*(t-s) for j,s in enumerate(x)] for i,t in enumerate(x)]
    row=list(map(sum,B))
    assert sum(row)==0
    direct=[]
    for signs in product((-1,1),repeat=5):
        phi=[F(0)]
        for z in signs:phi.append(phi[-1]+F(z,5))
        val=sum(B[i][j]*(phi[i]-phi[j]) for i in range(6) for j in range(6))
        assert val==2*sum(a*b for a,b in zip(phi,row))
        direct.append(val)
    optimum=2*sum(abs(sum(row[:i])) for i in range(1,6))/5
    assert max(direct)==optimum and min(direct)==-optimum
    print('discrete phase derivative optimum',optimum)
p=2
n,m=14000,9000
assert p*(n+2*p*m)==100000
cost=8*(F(p,n)+F(p+p*p,2*m))
print('risk times squared response floor <=',cost)
assert cost<F(382,100000)
