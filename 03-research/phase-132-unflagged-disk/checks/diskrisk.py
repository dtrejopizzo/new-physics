from fractions import Fraction as F
from itertools import product
d=F(99,100)**2
values=[1+F(3,4)*x*y-F(1,2)*(x*x+y*y) for x,y in product(range(-2,3),repeat=2)]
assert (min(values),max(values))==(-6,1)
risk=(F(2,35000)+7*(1-d)/15000)/d**2
assert risk<F(70,10**6)
assert F(999,1000)*(1-F(16,40000**2))>F(99,100)
print('kernel range', min(values),max(values))
print('risk upper bound',risk)
