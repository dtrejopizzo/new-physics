"""Rational bounds for the signed phase lift and binary stochastic kernel."""
from fractions import Fraction as F
for k in (3,5):
    u=F(2*k*k,1+k*k)
    v=F(k*(k*k-1),1+k*k)
    assert u>F(4,3)**2
    assert (2*u/v+F(1,2))<F(157,100)*F(4,3)
assert F(22,7)+4*(F(1,3)-F(1,81)+F(1,1215))<F(444,100)
d=F(1,50000)
e=16*d
a=F(4,5)
b=(F(16,100)+2*e)/(a-2*d)
off=(e+b*d)/a
q=F(995,1000)
assert max(b/q,off/(1-q))*(F(19,30)+2*d)<F(13,100)-e
assert F(8,5)-4*d>F(1599,1000)
assert (F(291,10000)/F(1599,1000))**2+F(9,100)*F(1,10**5)**3<F(183,10000)**2
print('phase speed < 1, variation < 4.44')
print('minimum kernel probability exceeds 0.001:',F(13,100)-e-b/q*(F(19,30)+2*d))
assert F(13,100)-e-max(b/q,off/(1-q))*(F(19,30)+2*d)>F(1,1000)
print('paid RMS < 0.0183')
