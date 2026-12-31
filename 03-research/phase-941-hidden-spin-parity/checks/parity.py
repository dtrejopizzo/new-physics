from fractions import Fraction as F
from itertools import product
signs=(-1,1)
for a,b,s in product(signs,repeat=3):
    W=F(a+b+2*a*b,4)
    assert abs(W)==F(2+a+b,4)
    assert W*s<=1-F(int(s<0),2)
for s,t in product(signs,repeat=2):
    labels=set()
    for i,j in product(signs,repeat=2):
        labels.add((s*i,t*j))
        assert s*t*(s*i)*(t*j)==i*j
    assert len(labels)==4
for i in range(101):
    r=F(i,100)
    assert (1-abs(2*r-1))/2==min(r,1-r)
assert F(28285,10000)**2>8
e=F(2,10000)
assert F(55,1000)**2>F(3,1000) and F(35,1000)**2>F(12,10000)
assert F(55,1000)+e+F(28285,10000)*(F(35,1000)+e)<F(155,1000)
assert 1-4*F(155,1000)**2>F(9,10)
print('spin sectors, all masks, 101 unflagged parity priors and score bound passed')
