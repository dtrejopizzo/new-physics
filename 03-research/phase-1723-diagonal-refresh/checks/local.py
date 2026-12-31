from fractions import Fraction as F
from math import comb
from itertools import product
N,d=100000,25
bad=6*(N+1)*comb(d,13)*F(1,50)**13
loss=(F(800+317)**2+(N+317)**2)/N
lower=(1-bad)*F(13383,10000)-bad*loss
assert lower>F(1338,1000)>F(4,3)
print('event upper',bad,'trace lower',lower)
depth=21-2+12*d+2*d+2-5+16+25+48+36
assert depth==491
print('serial density depth',depth,'storage ratio',depth*100)
for b,a,x in product(range(2),repeat=3):
    # Old input x, parity b, X report a. Track transfer modulo common 1/2.
    y=x^b
    assert (y^b)==x and (-1)**(a*x)*(-1)**(a*(y^b))==1
for t in range(2*d):
    edges=[(i,(i+t)%(2*d)) for i in range(d)]
    assert len(set(j for i,j in edges))==d
assert len({(i,(i+t)%(2*d)) for t in range(2*d) for i in range(d)})==2*d*d
print('transfer and probe schedule OK')
