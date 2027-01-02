from fractions import Fraction as Q
from math import factorial
pi=Q(22,7)
tau=Q(1,10**5)
a=Q(1,10**12)
h=Q(1,10**25)
beta=Q(1,10**58)
theta=pi+Q(1,1000)
lip=2*pi*theta/tau**2
mu=2*Q(6,10)*(1+theta)**2
assert mu*mu+mu<30**2
err=8*h/a+(tau+a)*(60*h*lip+4*beta/h**2)
assert err<Q(1,10**10)
assert 30*lip*tau*a<Q(1,10000)
rho=Q(45,10**6)+2*Q(121,100000)+Q(541,1000)*Q(1,1000)+4*Q(541,1000)/100+Q(7,1000)
assert rho<Q(32,1000)
N=100000
lower=(1-N*Q(32,1000)**4)**2-4*N*err
assert lower>Q(8,10)
g=Q(108,1000)
x=45000*g*g/64
upper=(Q(2,55000)+Q(2,45000))/(3*g/4)**2+4/sum(x**j/factorial(j) for j in range(21))+4*N*err
assert upper<Q(14,1000) and lower>57*upper
print('residual < 1e-10, delay error < .0001, overlap upper',rho)
print('signal risk > .80, joint risk < .014, ratio > 57')
assert Q(997,1000)*Q(98,100)**3*Q(707,1000)*(Q(573,1000)**2-Q(1,10000))/2>g
