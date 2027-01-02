from fractions import Fraction as F
from math import factorial
a=F(1,10)
X=a**4/12-a**5/20
Y=a**5/20-a**6/30-X/2
C=900*(28*Y*Y-X*X)/a**5
assert C==F(244718,10**7)
assert 4*F(22,7)/a<126
assert 10*(1+1/(1-a))**2<(67*a)**2
assert 167**2<175**2*(1-80*a**3)
assert 126**2+67**2<2*102**2
assert 2*(126+67+175)+102==838
N=100000
risk=(4-2*C*C)/(N*C*C)
assert risk<F(67,1000)
gap=C/4-F(1,1000)
assert gap>F(51,10000)
x=2*N*gap**2
assert F(1,1)/sum(x**j/factorial(j) for j in range(20))<F(6,1000)
print("contrast",C,"risk",risk,"robust score gap",gap)
