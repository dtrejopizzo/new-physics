from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**i/factorial(i) for i in range(48))
r=F(986,1014)**2
A2=F(1,1)/F(592,10000)
L=F(96,100)*F(9999,10000)*A2
M=A2/F(9999,10000)
e=F(86,100000)
assert F(8,10)*r/F(1061,1000)*L*F(953,1000)>11
assert 15*r*L*F(1635,100000)>F(374,100)
assert 15*M*F(1705,100000)<F(434,100)
assert M*(1+e)**2<17
assert F(8,10)*F(996,1000)*F(96,100)*A2/3>4
m=20000
h=F(35,10000)
rho=F(3,10000)
def mass(w): return w*min(1,w/rho)**2
bias=F(65,10)*F(9,4)*h
theta=F(1,10)
y=11*h*(1-bias*bias/2)*(theta-theta**3/6)
risk=tail(4*m*mass(h/4))+4*tail(m*y*y/(17*h+2*y/3))
print("radius and risk upper millionths",int(2*(theta+bias)*10**6)+1,int(risk*10**6)+1)
assert risk<F(1,10)
assert 34*F(1,12)**2<F(1,4)
