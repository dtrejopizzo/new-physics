from fractions import Fraction as F
from math import factorial
b=F(1,10000)
k=1200
X=2160
lam=(X+b/(1-b))/2
t=F(1,10)
upper=1+t+t*t/2+t**3/6/(1-t/4)
decay=k*t-lam*(upper-1)
assert decay>6 and sum(decay**i/factorial(i) for i in range(24))>500
m=F(499,500)**2
assert m>F(996,1000) and 1/m<F(1013,1000)
a=b/(1-b)/X
release=F(X,2*k)*m*(1-2*k*a)
assert release*F(9,10)>F(8,10)
assert 4650**2>X/b
assert 4650*F(1,100)*F(1001,1000)*F(4111,1000)<192
assert 4650*F(1,100)*F(1001,1000)*(15000+5**3*b/(2*(1-b)))<700000
print("tail exponential lower hundredths",int(100*decay))
print("release and registered lower millionths",int(release*10**6),int(release*900000))
print("action per attempt and per calibration budget",k*X,20400*k*X)
