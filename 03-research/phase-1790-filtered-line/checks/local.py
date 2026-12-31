from fractions import Fraction as F
from math import factorial
pi=F(22,7)
r=F(26,15)
assert r*r>3
eps=(2*pi+3*r*pi*pi/8)/20000
d2=2*pi*pi*r*300/100000**2
d=F(102,100000)
assert d*d>d2
q=F(31,10000)
a=(100000*q-250)**2/(200000*q)
assert sum(a**k/factorial(k) for k in range(14))>100
err=2*q+5*eps+d
assert err<F(104,10000)
for title,v in [('sea',eps),('leakage square',d2),('uniform error',err)]:
    print(title,'upper x1e9',-int(-v*10**9//1))
