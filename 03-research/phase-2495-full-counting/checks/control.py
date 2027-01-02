from fractions import Fraction as F
from itertools import product
from math import comb
n=0
for a,b,c,d in product(range(16),repeat=4):
    x,y=a-b,c-d
    r=max(0,abs(x)-abs(x-y))
    assert r*r<=max(a*c,b*d)
    n+=1
for q,d in product(range(2,21),repeat=2):
    R,l,w=2*q-1,2*q+2,F(1,2*d+2)
    assert 2*q+1+1==l and R>=3 and 2*q*q>l
    cost=(3*w/4)**R*2/((d-1)*4*d*w*w*comb(R,2))*F(2*q-2,2*l*(4*q*q+5))**2
    assert 0<cost<1
    if q==d==2:
        print('Q=d=2 fractional loss lower bound in limit',cost)
print('Row inequalities',n,'parameter pairs',19**2)
