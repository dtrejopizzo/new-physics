from fractions import Fraction as F
from math import comb
from itertools import product
for D in range(1,9):
    d=2*D
    latin=[(i,j,(i+j)%d) for i,j in product(range(d),repeat=2)]
    for a,b in [(0,1),(0,2),(1,2)]:
        assert len({(t[a],t[b]) for t in latin})==d*d
    s=comb(d+2,3)
    print('D',D,'pilot',d*d,'cube',s,'total cap',d*d+s,'full fourth cap',d*d+d*s)
def below(n,p,k):
    return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k))
def ceil(x):
    return -(-x.numerator//x.denominator)
# 36 blocks of 360 and 56 blocks of 650 shots each. Seven short settings of 200.
miss=36*below(360,F(1,10),10)+56*below(650,F(1,20),10)+7*below(200,F(2,5),10)
print('calibration attempts',36*360+56*650+7*200,'remaining',100000-(36*360+56*650+7*200))
print('probability some block below ten clicks, upper ppm',ceil(miss*10**6))
# Two latent point sanity check for all marginals
rows=[[F(i,7) for i in (1,2,3,4)],[F(i,7) for i in (2,3,5,6)]]
from math import prod
law={b:sum(prod(z if t else 1-z for z,t in zip(r,b)) for r in rows)/2
     for b in product((0,1),repeat=4)}
for mask in product((0,1),repeat=4):
    assert sum(v for b,v in law.items() if all(not t or bit for t,bit in zip(mask,b)))==sum(prod(z for z,t in zip(r,mask) if t) for r in rows)/2
