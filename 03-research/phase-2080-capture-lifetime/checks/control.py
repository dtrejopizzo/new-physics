from fractions import Fraction as F
from math import factorial
D=512
n=26
width=F(1,64)
assert F(1,16)+n*width<F(1,2)
assert D*width/4==2
x=F(2,5)*D/8
assert sum(x**j/factorial(j) for j in range(40))>2**n
# L2 norm of a unit-mass spectral kernel on length < 1 is >=1.
# envelope onset 8192, shift <=512, outside norm squared <=
# 2 integral_R^infty 2^(-sqrt(t/2)) dt per packet.
assert 8*2*4*(64+4)<2**16
N=100000
tv=4*N*F(1,2**n)
assert (1-tv)/2>F(497,1000)
print('support half-width',F(1,16)+n*width,'gate-independent lower millionths',int((1-tv)*500000))
