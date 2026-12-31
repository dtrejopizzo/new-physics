from fractions import Fraction as F
from math import comb
N=100000
a=F(comb(16,8),2**16)
assert a>F(19,100)
leak=F(1,5**16)
residual=F(1,10**10)
loss=residual+leak
# One occupied or empty noise mode, trace distance at most 3 loss / 2.
penalty=4*N*10*F(3,2)*loss
R=F(43055,10**6)+penalty
L=F(98307,10**6)
assert R<L
print('tail upper in trillionths',-(-leak*10**12//1))
print('risk penalty upper, risk upper, reduction floor in millionths',-(-penalty*10**6//1),-(-R*10**6//1),int((1-R/L)*10**6))
pi=F(22,7)
x=F(2,25)
assert (pi*x)**16/(a*residual)<213
assert 8*pi*(pi*x)**7< F(1,100)
assert F(1,100)**2/(a*residual)<2300**2
assert 213<15**2 and 100*15<2300
assert 2300+15*213/2<3900
assert 17/x<213
