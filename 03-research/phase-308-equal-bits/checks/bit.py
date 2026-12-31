from fractions import Fraction as F
pi0=F(314,100)
pi1=F(22,7)
A=F(65,66)
B=F(67,840)
r=F(97,100)
c2=A*B*(1-F(64,1000)*F(3,5))**2/(9*pi1**2)
s=(A+B/3)/(2*pi0)
# d in [.09,.10], G in [.8,.82]
assert 1-2*F(1,10)-F(82,100)*s>0
var=F(18,100)+F(82,100)*F(8,10)*s+F(2,1000)
upper=var/(4*F(64,100)*r*c2*96000)+F(1,4)*(F(9,100)+F(11,100)*F(89,100)+F(2,1000))/(4000*F(64,100))
# Immediate stream
assert r*c2>F(28,1000)**2
assert upper<F(387,10000)**2
extra=1/(2*F(8,10)*F(28,1000)*96000)+F(1,2)/(4000*F(8,10))
print('MSE upper millionths',int((F(387,10000)+extra)**2*10**6)+1)
# Memoryless upper information bound
G=F(8,10)
M=(1-F(17,100)*F(2,5))/(108*pi0**2)
assert M<F(30,1000)**2
Smin=A*(1-F(4,100)/3)/(2*pi1)
Dmax=A*B/(12*pi0**2)
pmin=F(9,100)+F(32,100)*Smin-G*G*r*Dmax-G*F(15,1000)
I1=(G*F(3,100)+G*G*M)**2/(pmin*(1-pmin))
I2=(2*G*G*M)**2/(F(1,100)*F(99,100))
lower=1/(100000*max(I1,I2)+4*pi1**2)
print('discord lower',pmin,'MSE lower millionths',int(lower*10**6))
assert F(1,100)<pmin<F(1,2)
assert lower>F(1714,10**6)
assert (F(387,10000)+extra)**2<F(1529,10**6)
assert F(1529,1662)<F(921,1000)
assert F(1529,1714)<F(893,1000)
