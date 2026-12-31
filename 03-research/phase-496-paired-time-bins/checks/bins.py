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
real=F(441,4)-289*V/K
imag=90*V/K
bias=imag/real
theta=F(18,100)-bias
var=68*(F(34,21)+F(21,34))*(real+289*V/K)/(m*W)+F(68**2*K,m*m*W*W)
risk=var/(real*(theta-theta**3/6))**2
assert 0<theta<1
p=F(8,10)*F(996,1000)*F(96,100)*A*F(3,10000)
miss=1/sum((20000*p)**i/factorial(i) for i in range(40))
print("upper millionths for bias and combined risk",int(10**6*bias)+1,int(10**6*(risk+miss))+1)
assert risk+miss<F(56,1000)
