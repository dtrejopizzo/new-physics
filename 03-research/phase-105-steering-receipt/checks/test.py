"""Rational margins for an all-record two-basis test."""
from fractions import Fraction as F
from math import factorial
delta=F(1,500)
assert 2*delta/3 < F(37,1000)**2
assert sum(F(7,10)**j/factorial(j) for j in range(5))>2
r=F(96,100)*(F(1414,1000)/10-F(37,2000)-F(7,1000))
assert F(1414,1000)**2<2 and r>F(11,100)
b=F(10077,16000)
x=(3*(2*b-F(3,4))-F(1,100))/2
y=F(113,100)
assert (x-x**3/6)**2>F(46,100)
assert 1-x*x/2+x**4/24<F(74,100)
assert 1-y*y/2+y**4/24-y**6/720>F(42,100)
t=F(3,100)
l=F(15,1000)
noise=F(1,10000)
trusted=F(1,100000)
p=F(31,1000)
mean=r*(F(46,100)-p)-p/2-2*noise
second=(1-F(42,100)**2+p*p)*F(87,100)+4*noise
assert l/t==F(1,2)
slack=l*trusted*(1/t+2)/2
inv=(1+slack)*(1+(noise-l*mean+l*l*second/(1-2*l))/2)
N=100000
assert 0<inv<1
x=N*(1-inv)
print("coherence lower",r,"mean lower",mean,"second upper",second)
print("exponential power margin",x)
assert sum(x**j/factorial(j) for j in range(31))>10000
