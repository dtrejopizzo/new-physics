from fractions import Fraction as F
d,L=256,128
pi=F(22,7)
delta=F(1,4*d)
w=delta/(8*d)
D=1000000000
v=F(1,250)
assert D>pi*d/delta
assert F(1,100)+F(5,9)<1
rho=pi*pi/(12*64)
assert F(1,60)**2<4*F(1,6)*F(3,5040)
def sinc(k):
    x=(pi*k/d)**2
    return max(0,1-x/6+x*x/120-x**3/5040)
J=1-(F(3,8)+pi/L)**2/2
raw=F(1,d)+F(2,d*d)*sum((d-k)*sinc(k)**2 for k in range(1,d))*J
tail=((pi/w+pi*d/delta+F(3,2))/D)**2
def full(x):
    return F(16,25)*x+F(9,25*d)
lower=full((1-rho)*raw-tail)
upper=full(F(1,d)+F(2,d*d)*sum((d-k)*min(1,2*v/(k*delta-w)) for k in range(1,d)))
moment=F(d-1,d)*sinc(1)*(1-(delta*F(3,2))**2/2)*(1-2*rho)
lip=F(16,25)*(2/pi*moment-4*(d-1)*tail)
for key,x in [('routing error',rho),('tail',tail),('lower',lower),('upper',upper),('gap',lower-upper),('moment slope',lip)]:
    print(key,int(x*10**6),'ppm floored')
assert lower>F(382601,10**6) and upper<F(143055,10**6)
assert lower-upper>F(239547,10**6)
assert lip>F(359,1000) and tail<F(55,10**6)
assert full(F(1,2))<F(327108,10**6)
