"""Exact scalar constants for interval calibration, bounds and blind direction."""
from fractions import Fraction as F
from math import factorial
n=50000
lam=F(1,16)/F('1.01161')
k=F('.005622')
a=F('.0633')
L,U=F('.99'),F('1.01')
v,V=F('.0099'),F('.0101')
R=F('.03')
cap=F('.01043')
assert R<=3*V and a*R<1
assert a*(1-a*R)*L**2>lam
correction=a*v/2*(1-a*R/4)
assert lam*k+correction>a*cap
assert F('.005')+F('.003')+F('.002')==1-L==U-1
e=n*(cap-(V+V*V/(2*(1-V)))/2-U**2*F('.005')/(1-V))
assert e>10
def partial(x):
    return sum(F(x**i,factorial(i)) for i in range(80))
assert partial(10)>22000
assert F(626433,10**6)-F(1,22000)>F(626387,10**6)
assert 2*n*10**15<partial(50)
print('monitor threshold',n*cap)
print('overflow exponent lower',e,'overflow below 1/22000')
print('power above 626387 millionths')
print('blind coordinate coupling error below 1e-15')
