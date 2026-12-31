from fractions import Fraction as F
from math import factorial
delta=F(1,10**13)
g=F(9,10**14)
assert g*sum(F(31**i,factorial(i)) for i in range(90))>1
assert delta-F(3,10**15)>g
h=F('.003')
err=14*(1980*h)**34/factorial(34)
assert 34**2/h<621**2 and 621**2*h*err**2<g
assert 196*F(1,10**15)*(F('.25')/F('.247'))**32<4*g
assert 14**2*(5580+4)**2<g*(27*10**10)**2
assert 27*10**10+622**3//2<28*10**10
r=F('0.000000064')
assert r*r>F(4,10**15)
z=F('0.000000317')
assert z*z>delta
u=F('0.000000031')
assert u>2*(F('.0001')+F(1,10**8))**2+F(1,10**8)+F(1,10**14)
L=(z+r+u)**2+r*r
noise=18*L/(1-L)
assert 3/sum(F(40**i,factorial(i)) for i in range(110))<F(4,10**9)**2
assert 2*(delta+u)+2*(noise+F(8,10**9))<F('.00000027')
penalty=(noise+4*(delta+F(2,10**14)))*100000*F('.16')
assert penalty<F(6,10**8)
print('action < 93; peak < 622; slew < 2.8e11')
print('success block error < 2.7e-7; cold adaptive penalty < 6e-8')
