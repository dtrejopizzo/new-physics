"""Rational enclosures for the assignment variance and joint risk."""
from fractions import Fraction as F
n,m=50000,3000
assert 40000+2*3500+2*1500==n and m==2*1500
b=F(1,12)
f=F(n,n-1)
P=2*f*(F(1,40000)+(1-F(99,100)**2)/7000)
R=F(276,100000)
Q=F(189,1000000)
assert f/3000 < F(183,10000)**2
assert 2*b*b*(F(183,10000)+F(5,1000))**2 < R**2
assert 4*b*b*m/((n-m)*(n-1)) < Q**2
upper=(P+R**2+2*R*Q)/F(975,1000)**2
print("blinded joint MSE below",upper)
assert upper < F(68,10**6) < F(70,10**6) < F(1,99**2)
