from fractions import Fraction as F
from math import factorial
eta=F(4,5)
# Pilot radial and transverse tolerances via directional Bernstein
# variance <= 2/eta, centered bound 2/eta+1
def exponent(n,t,v,b):
    return n*t*t/(2*(v+b*t/3))
n=10000
e=exponent(n,F(11,100),2/eta,2/eta+1)
assert e>22
assert sum(F(22)**k/factorial(k) for k in range(60))>3*10**9
assert F(11,89)<F(1,8)
delta=10*F(10,25**16)
risk=1/(90000*eta*(1-F(1,64)))+F(16,3*10**9)+4*100000*delta
# g(0.1)<0.0008
assert F(65,1000)**2-F(1,10000)>(F(65,1000)-F(8,10000))**2
info=2*(eta**3/2+eta**2*(1-eta)*F(216,1000))
assert risk<F(142,10**7)
assert 1/(1+100000*info)-4*100000*delta>F(176,10**7)
print('Pilot exponent',e,'direct upper',risk,'cyclic lower',1/(1+100000*info))
