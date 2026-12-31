from fractions import Fraction as F
from math import comb, factorial, isqrt
# Infinite convolution tail, total half-width 4/2^J.
J=6
h=F(4,2**J)
assert h==F(1,16)
centres=[F(k-4,5) for k in range(9)]
assert centres[-1]+h<1 and centres[1]-centres[0]>2*h
for m in range(7):
    assert sum((-1)**k*comb(7,k)*centres[k]**m for k in range(8))==0
# At R>=4096 each normalized packet has time amplitude
# <= 2^(-sqrt(R)/2) and each combined packet <= 3 times that.
# Factor out 2^(-sqrt(R)/2) from the tail integral.
# 36 integral_64^infty u exp(-u/4) du < 1.
assert 36*4*(64+4)<2**16
# For p=1/2, a=1 the TV ceiling is 2N b_7.
q=F(2,3*15)
root=F(isqrt(q.numerator*10**24//q.denominator)+1,10**12)
risk=(1-2*100000*root/(factorial(7)*2**6))/2
assert risk>F(43,100)
print('J',J,'halfwidth',h,'vanishing moments',7,'risk floor millionths',int(risk*10**6))
