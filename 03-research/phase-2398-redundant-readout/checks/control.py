from fractions import Fraction as F
from math import factorial
def tail(t):
    return 1/sum(t**k/factorial(k) for k in range(65))
def u(x):
    return 1-(1-x)**2
assert 2*u(F('.601'))**4<1<2*u(F('.602'))**4
assert (2-F('.586'))**2<2<(2-F('.585'))**2
eta=F('.85')
assert 2*eta**8<1 and u(eta)==eta**2+2*eta*(1-eta)
f=F('.000005')
assert tail(F(13))<f/(1+f)
e=64*f+16*F('.00002')
assert F('2.646')*u(eta)**2-2*e>F('2.52')
assert F('.163')*u(eta)**2+F('3.415')*e<F('.16')
assert (F(384,15000)+F('.16')**2)/F('2.25')+8*tail(F(3750)/(192+F(28,3)))<F('.024')
assert tail(4500*F('.26')**2/32)+tail(F(25))<F('.00008')
assert 8*15000*f==F('.6')
print('fair threshold in (.601,.602), fixed fallback crossing in (.585,.586)')
print('station survival',u(eta),'risk < .024, each local error < .00008')
