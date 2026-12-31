from fractions import Fraction as F
from math import isqrt
n=47500
u=F(493,6000)**2
s=F(isqrt(12*10**24//n)+1,10**12)
assert s*s>=F(12,n)
risk=(F(24,n)+u*u+F(4,3)*u*s)/(1-u)**2+F(2,10**6)
print('risk upper millionths',-(-10**6*risk//1))
assert risk<F(730,10**6)
