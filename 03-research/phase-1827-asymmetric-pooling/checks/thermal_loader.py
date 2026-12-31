from fractions import Fraction as F
pi=F(22,7)
tail=(2*pi)**4/(3*256**4)
eta=F(4,5)
assert eta*(1-tail)>F(7999,10000)
fault=5*eta*tail/(1-eta*(1-tail))
# Uniform corruption of individual scores, including nonzero mean shift.
b=F(183,100000)+8*F(1,10000)+6*F(15,100000)
eps=F(21,10)**3/(6*16**2)+F(1,20)/64+F(21,10000)
assert eps**2+F(1,100)*(F(21,10)*F(15,1000))**2<F(1,10000)
assert fault<F(25,10**7)
risk=F(393,100)+16*fault+2*(1+b)*8*fault+50000*(16*b*fault+64*fault**2)
assert risk<F(394,100)<F(10125,2546)
assert 5**3<12**2 and 5**5<56**2
assert 8*pi**2/3<36 and 32*pi**4/3<33**2
v=6*F(9,4)+2**3*12/2
a=33*F(9,4)+F(3,2)*4*6*12+F(3,4)*32*56
assert v<62 and a<1900
assert 2*F(9,4)+v/100<6 and v+a/100<82
print('band half-width 256, carrier 512, time unit capture duration')
print('out-of-band mass <=',tail)
print('five-port thermal fault < 25/10000000')
print('envelope command < 6, slew < 82, response time 1/100')
print('scaled risk < 3.94 < 10125/2546')
