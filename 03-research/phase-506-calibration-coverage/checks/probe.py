from fractions import Fraction as F
from math import factorial
n=100000
m=32000
d=64
a=F(1,d)
p=F(49,121)*(1-a*a)
assert n*p>m
assert 2*n*(p-F(m,n))**2>100
short=1/sum(F(100)**i/factorial(i) for i in range(20))
assert short<F(1,10**10)
assert F(2*d,m+d)<F(64,1000)**2
risk=2*a+2*F(64,1000)+F(2,100)+short
assert risk<F(18,100)
print('calibration contribution to expected trace distance < 0.18')
print('probe attempts',n,'retained',m,'bins',d)
