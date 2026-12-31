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
upper=var/(4*F(64,100)*r*c2*96000)+F(1,4)*(F(9,100)+F(11,100)*F(89,100))/(2000*F(64,100))
M=(1-F(17,100)*F(2,5))/(108*pi0**2)
assert M<F(30,1000)**2
a=15*pi0/(2*F(68,100))
p=a*M-F(30,2000)
assert 0<p<F(1,2)
I=F(64,100)*M/min(F(9,100)/(4*F(32,100)*F(68,100)),F(9,100)+F(64,100)*p*(1-p))
lower=1/(100000*I+4*pi1**2)
print('MSE upper millionths',int(upper*10**6)+1)
print('MSE lower millionths',int(lower*10**6))
assert upper<F(1514,10**6) and lower>F(1560,10**6)
assert upper<F(97,100)*lower
assert lower>F(1662,10**6) and upper<F(912,1000)*lower
