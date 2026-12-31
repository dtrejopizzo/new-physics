from fractions import Fraction as F
from math import factorial
def lower(x):
    return sum(x**i/factorial(i) for i in range(45))
p=F(8,100)
n=50000
k=106
assert lower(F(694,1000))>2 and lower(F(406,1000))>F(3,2)
assert 500-k*F(694,1000)>426
assert lower(F(160,3)-k*F(406,1000))>25000
assert lower(100-k*F(694,1000))>10**10
assert lower(107*F(2,7)-F(80,3))>40
floor=1-2*k/(n*p)
risk=(24/(1-p)+F(2,10)/p)/n/floor**2+F(4,10**10)
a=F(975,1000)
r=F(87,100000)
assert risk<F(64,100000)
assert F(64,100000)/a < F(78,100)*a*r
assert F(64,100000)+(1-a)*F(2,1000)<r
print('gain floor',floor,'weighted risk below',risk,'matched classical floor',a*r)
assert lower(141*F(6,13)-F(3,5)*80)>10**7
full=(24/(1-p)+F(8,100)/p)/n/F(93,100)**2+F(1,10**7)
print('always-answer risk below',full)
assert full<F(63,100000)<F(73,100)*r
