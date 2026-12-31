from fractions import Fraction as F
from math import comb, factorial
q=4
for k in range(1,q+1):
    # Aggregate retained traces for diagonal and off-diagonal generators
    diag=q-1
    off=2*comb(q,2)*F(k-1,q-1)
    assert diag+off==q*k-1
    print(k,(diag+off)/(q*q-1))
# For each energy difference all common XZ tag contributions cancel.
for i in range(q):
    for j in range(q):
        counts={}
        for x in (0,1):
            for z in (0,1):
                gap=(2*x-1)*2*q+i-j
                counts[gap]=counts.get(gap,0)+(-1)**z
        assert 0 not in counts and not any(counts.values())
pi=F(22,7)
assert 9*comb(32,16)>2**32
assert 12**2*5<27**2
assert (12*pi*(16+2*1008)*F(9,4)+F(27**3,2))<185000
assert sum(F(13,8)**i/factorial(i) for i in range(7))>5
tv=3*16*2*F(1,4)**16
v=F(24,25)
p=F(4,5)
cap=F(7,15)/9
full=p*v*v/9-F(4,3)*tv
threshold=F(67,1000)
assert full>threshold>cap
print('tv',tv,'control',cap,'loaded',full,'threshold',threshold)
for shots,radius in [(25000,F(0)),(100000,F(1,200))]:
    for margin in (threshold-cap,full-threshold):
        margin-=F(4,3)*radius
        assert margin>0
        exponent=2*shots*(margin/F(4,3))**2
        L=sum(exponent**i/factorial(i) for i in range(30))
        print(shots,radius,'error upper millionths',-(-10**6/L//1))
        assert L>500
