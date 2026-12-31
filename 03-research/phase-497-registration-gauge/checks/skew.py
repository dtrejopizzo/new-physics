from fractions import Fraction as F
from math import factorial
W=F(28,1000)
K=1024
m=40000
A=F(1,1)/F(592,10000)
L=F(96,100)*A*F(9999,10000)
M=A/F(9999,10000)
r=F(986,1014)**2
assert 15*r*(1-M*F(3,100))>F(69,10)
assert 15*M*F(301,10000)<F(77,10)
assert F(8,10)*r/F(1061,1000)*L*F(918,1000)>F(21,2)
assert M*F(1001,1000)**2<17
V=F(10)
def risk(e):
    perturb=289*V*e/W
    real=F(441,4)-289*V/K-perturb
    imag=90*V/K+perturb
    bias=imag/real
    theta=F(18,100)-bias
    var=68*(F(34,21)+F(21,34))*(real+289*V/K+perturb)/(m*W)+F(68**2*K,m*m*W*W)
    assert 0<theta<1
    return var/(real*(theta-theta**3/6))**2
p=F(8,10)*F(996,1000)*F(96,100)*A*F(3,10000)
miss=1/sum((20000*p)**i/factorial(i) for i in range(40))
for ticks in [20,30,35,40]:
    print(ticks,int((risk(F(ticks,10**6))+miss)*10**6)+1)
assert risk(F(35,10**6))+miss<F(94,1000)
# Two groups of n attempts. Estimate clock and delay from retained times.
n=10**10
u=F(3,10**6)
R=F(91,1000)
assert R**2<F(1,100)
assert 2*(n//2)*u*u/R**2>10
assert sum(F(10**i,factorial(i)) for i in range(20))>10000
assert 2*u+F(6,1)*R*u/F(6,100)<F(35,10**6)
