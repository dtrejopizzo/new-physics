from fractions import Fraction as F
from math import comb
r=F(3,10)
def cap(L):
    return F(6,comb(2*L,L))+F(9,8)*F(1,2**(L-1))/(1-r)
assert cap(3)==F(393,560)
assert cap(4)<F(3,10)
# Coefficients of t + 2t(1-t) + 2(t-3/4)^2
assert (2*F(3,4)**2,3-4*F(3,4),-2+2)==(F(9,8),0,0)
risk=1/(1+98667*cap(3)*r*r/10)-F(2,10**7)
assert F('.001601')<risk<F('.004415')
assert F(1,4)<cap(3)<1
print('trace fractions L=3,4:',cap(3),cap(4))
print('physical risk floor millionths rounded down:',risk*10**6//1)
