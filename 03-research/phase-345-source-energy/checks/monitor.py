"""Rational checks for the Gaussian monitor and a burst schedule."""
from fractions import Fraction as F
from math import factorial
n=50000
t=16
k,g=F('0.005622'),F('0.01161')
lam=1/(t*(1+g))
v=F('0.01')
r=1-lam*v
cap=F('0.0106')
assert 0<lam<1 and r>0
assert cap<r*(k+v/2)
b=F('0.005')
s=2
u=s*v
assert 0<u<1
# -log(1-u) <= u+u^2/(2(1-u))
exponent=n*(s*cap-(u+u*u/(2*(1-u)))/2-s*b/(1-u))
assert exponent>40
assert sum(F(40**i,factorial(i)) for i in range(100))>10**17
assert 500*1**2/2==n*b
assert cap*n==530 and k*n==F('281.1')
print('inverse scale',lam,'noise correction',r)
print('true budget',n*b,'noisy threshold',cap*n)
print('overflow exponent lower',exponent,'overflow below 1e-17')
