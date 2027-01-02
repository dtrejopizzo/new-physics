from fractions import Fraction as F
from math import comb
eps=F(7,10**8)
g=5*eps
L=g*498*499/2
assert L<1 and (1-L*L/2)>0
for m in range(3,501):
    for j in range(m):
        b=(m-j)*(j+1)
        c=j*(m-j-1)
        assert b-c==m
        assert 2*m>L*L*b
    for k in range(1,m):
        assert comb(m-1,k)*k==comb(m-1,k-1)*(m-k)
print("positive determinant margin through 500, total drift",L)
q=sum(F(comb(500,k)*19**k,20**500) for k in range(4))
assert q<F(1,10**620)
assert 200*g**4 < F(2,10**12)**2
assert 10**24*g**4 < F(1,2)**2
assert F(1602439,10**9)+4*F(3,10**7)<F(1604,10**6)
print("200-block trace distance below 2e-12 conditional on M>=4")
print("even 10^24 blocks below 1/2 including rare flags by union bound" )
assert 10**24*g**4<F(1,4)**2 and 10**24*q<F(1,4)
