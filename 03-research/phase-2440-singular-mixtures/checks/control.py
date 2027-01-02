from fractions import Fraction as F
from itertools import product
for i,j in product(range(21),repeat=2):
    p,t=F(i,20),F(j,2000)
    x,y=(1-t*t)/(1+t*t),2*t/(1+t*t)
    assert x*x+((1-2*p)*y)**2==1-4*p*(1-p)*y*y
for u,v,d in product(range(-4,5),repeat=3):
    x,y,t=(u+v)*u,(u+v)*v,2*d*u*v
    assert (x+y)*t==2*d*x*y
for i,j in product(range(21),repeat=2):
    a,b=F(i,140),F(j,140)
    assert (F(1,16)+(a+2*b)/8>=F(1,14))==(i+2*j>=10)
print("441 dispersion, 729 parametrization and 441 threshold checks passed")
