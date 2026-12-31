from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(1+isqrt(10**24*x.numerator//x.denominator),10**12)
N=100000
k=15000
n=N-k
a=F(3,100)
eta=F(95,100)
floor=F(8,10)
p=F(27,100)+a
s=F(1223,1000)
# sqrt(2x(1-x)) concave, c+d=1/2
assert up(F(3,2))<s+F(2,1000)
assert up(2*F(23,100)*F(77,100))+up(2*F(27,100)*F(73,100))-F(2,10**12)>s-F(2,1000)
L=s*(1-2*a*a)-a
V=F(1,4)+2*(F(1,4)+a*F(64,100))**2
assert F(1,2)-2*F(23,100)*F(27,100)<F(64,100)**2
loss=(1-eta)/eta
linear=(V+2*p*loss)/n+2*p*p*loss/k
rem=2*(up(F(1,4*n)*loss/k)/floor+p/(eta*floor*k))
upper=N*(up(linear)+rem+a*F(2,1000))**2/L**2+N*8*a*a/2**600
lower=N/(2*N+F(22,7)**2/a**2)
print('millionths upper ceiling and lower floor',int(upper*10**6)+1,int(lower*10**6))
assert 2*k*(eta-floor)**2>=600
assert upper<F(440,1000) and lower>F(473,1000)
assert 310*a*a==F(279,1000)
# Z=1-2l sin²(t), X=sqrt(l) sin(2t)
for l in (F(1,10),F(1,2),F(1)):
    for h in (F(1,100),F(1,2),F(9,10)):
        assert 4*l*(1-2*h)**2+16*l*l*h*(1-h)+16*l*(1-l)*h*(1-h)==4*l
