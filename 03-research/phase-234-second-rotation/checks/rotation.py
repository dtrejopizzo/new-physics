from fractions import Fraction as F
from math import isqrt

scale = 10**15
def root(a):
    r = F(isqrt(a.numerator * scale**2 // a.denominator), scale)
    assert r*r <= a < (r+F(1,scale))**2
    return r

def test(b):
    return (1+16*b**4)**2-2

assert test(F('0.401121631461')) < 0 < test(F('0.401121631462'))
b, x, y = map(F, ('.41','.99','.85'))
K = 4*b**4
p, m = F(1,4)+K, F(1,4)-K
assert (m-K)*(1-m) > 4*K*K*m
L, H = [(m+p*z)**2+K*(1-z*z) for z in (x,y)]
D = (1-p-m*x)**2
cross = K*K*(1-x*x)*(1-y*y)
assert cross > (D-L)*(D-H)
a = root((L-H)**2+4*cross)
low = p+m*x+root((L+H+a)/2)
high = p+m*x+root((L+H+a+F(1,scale))/2)+F(1,scale)
assert F('1.000470779659') < low < high < F('1.000470779660')
print('onset in (0.401121631461, 0.401121631462)')
print('b=.41 x=.99 y=.85 perpendicular: normalized score in (1.000470779659, 1.000470779660)')
print('GSW1 below onset at same b')
