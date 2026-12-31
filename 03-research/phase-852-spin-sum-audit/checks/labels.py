from fractions import Fraction as F
from math import comb
reads=12500*10*42
e=12500*10*comb(21,11)*F(1,50)**11
assert reads==5250000 and e<F(1,10**8)
assert F(49367,10**6)+e<F(1,20) and F(968703,10**6)-e>F(96,100)
assert F('3.86')+4*100000*e<F('3.865')
for j in range(1,8):
    for m in range(-j-1,j+2):
        assert sum(abs(m-k)<=j for k in [-1,0,1])==sum(abs(m)<=k for k in [j-1,j,j+1])
print('reads',reads,'discrepancy bound',e)
print('conditional risk constant < 3.865')
