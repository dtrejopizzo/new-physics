from fractions import Fraction as F
from math import factorial
pi=F(22,7)
eps=F(1,8192)
g=4096
assert 2*F(9,16)*(1/F(3*g**3)+1/F(6*g**2))<eps**2
c=1-pi*pi/384
assert c>F(89,100)
eta=F(19,20)
err=(28*pi+16)*eps
S=F(141,100)*(1+c*eta)*eta**2-4*err
assert S>F(239,100)
assert sum(F(125,8)**j/factorial(j) for j in range(44))>4000000
print('tail coherence lower',c,'per-setting deviation',err)
print('raw CHSH lower',S,'50000 pairs threshold 2.10')
