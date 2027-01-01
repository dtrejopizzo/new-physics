from fractions import Fraction as F
from math import comb
pi=F(22,7)
def mu(k):
    return F(sum(comb(32,j)**2*(j-16)**k for j in range(33)),comb(64,32))
W=next(w for w in range(1,400) if mu(32)/w**32<=F(1,10**37))
print('first integer half width for leakage target',W)
err=mu(32)/W**32
delay=F(4,10**20)
d=2*F(1,10**36)+err+(2*pi)**2*mu(2)*delay**2
print('defect ceiling times 1e39',int(d*10**39)+1)
assert d<F(24,10**37)
e=400000*d/(1-d)
assert e+F(328,10**36)<F(1,10**30)
print('derivative moment',mu(2))
assert W==97 and mu(2)==F(256,63)
a=pi/50+F(16,W)
assert 4*a**32*10**18<1 and 128*pi*a**31*10**18<100
assert pi/50/(1-(pi/50)**2/2)<F(7,100)
b=1+F(7,100)**2
assert 33**2*pi*b**33/F(6,100)<300**2
der=pi*b*(300*32*33/F(6,100)+32*300)
assert der+F(300**3,2)+2*pi*320*300<40000000
print('peak and slew caps',300,40000000)
