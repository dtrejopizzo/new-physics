"""Rational margins for the local rank split and score rotation."""
from fractions import Fraction as F
c=F(1,60)
alpha=F(43,25)
r=F(22,25)
line=F(5,18)
def margin(name,x):
    assert x>0,(name,x)
    print(name,x)
margin("zero intercept",F(1,9)-2*c)
margin("zero slope",1-2*(line+2*c))
margin("one tilt",F(5,36)-c)
margin("one eigenvalue",1-4*alpha/18-4*c)
margin("one tail",1-2*(line+2*c))
margin("large mixing",F(1,10)-(F(36,125)-line+2*c)*F(11,5))
Z=F(5,18)
slope=(4*alpha/49+(alpha+F(536,75)*F(4,9))/(1+Z)**2)/(4*r*r)
intercept=F(5,9)-(F(5,7)+F(5,23))/2-3*c
margin("two at projection",intercept)
margin("two endpoint",intercept+(1-slope-(line+2*c)/r)/10)
margin("three", (line-2*c)*r-alpha*(1-r))
margin("four",line-2*c+r-alpha/(2*r))
v=F(6,25)
k=F(50,9)
w=F(5,3)
eta=F(4,5)
assert eta**2*k*v*v<F(1,4)
cost=k*k*v*v*24*w*w+24*w/2
margin("rotation",300-cost*F(10,8)/eta**2)
