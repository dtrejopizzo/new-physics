from fractions import Fraction as F
from math import factorial
n=16000
def tail(t):
    return 1/sum(t**k/factorial(k) for k in range(70))
def prob(u):
    return tail(n*u*u/(192+56*u/3))
assert 12*prob(F('.31'))<F('.006')
for rho,cap in [(0,'.0107'),(F('.1'),'.0152')]:
    assert (F(384,n)+rho*rho)/F('2.25')+8*prob(F('.5'))<F(cap)
    print('mismatch',rho,'risk below',cap)
assert tail(4500*F('.30')**2/32)+tail(F(n,6)*(1-F(13500,n))**2)<F('.000004')
for x,y in [(F(3,5),F(4,5)),(1,0),(0,0)]:
    assert sum(F(24**2,3)*z*z for z in (-x,-y,1))<=384
assert n*6==96000
print('joint coverage > .994, each Bell error < .000004')
