from fractions import Fraction as F
from math import factorial
def tail(x):
    assert x>=0
    return 1/sum(x**j/factorial(j) for j in range(100))
def ceil(x):return -(-x.numerator//x.denominator)
pilot,run,n,k=49240,50760,6000,26000
assert pilot+run==100000
q,g,a,lam=F(85,100),F(43,100),F(23,24),F(89,100)
v=lam*F(96,100)
mu=pilot*q*F(994,1000)/6
r=F(75,1000)
b=F(5,1000)+F(1733,1000)*F(3,1000)
e=F(205,1000)
assert F(1733,1000)**2>3
assert mu>n and (r/g+F(6,1000)+b)/a < e-e**3/6
fail=6*tail((mu-n)**2/(2*mu))+12*tail(n*r*r/4)
D=1+3*a*a
m=run*q*D/6
assert m>k
short=tail((m-k)**2/(2*m))
c1=v*(1-e*e/2)
c2=1-2*e*e
assert c1<c2
cost=F(1,1000)+F(1733,1000)*F(12,1000)/2/a
base=c2*(1-2*(1-a)**2/D)-(c2-c1)/(1+a*a)-cost
contrast=lam*base
win=F(1,2)+contrast/(2*F(141422,100000))
cut=F(76,100)
assert win>cut and F(141422,100000)**2>2
null=tail(2*k*(cut-F(3,4))**2)
miss=fail+short+tail(2*k*(win-cut)**2)
print('mean herald floor',int(m),'wins required',ceil(k*cut))
print('contrast and win lower ppm',int(contrast*10**6),int(win*10**6))
print('null and miss upper ppm',ceil(null*10**6),ceil(miss*10**6))
print('sufficient tag multiplier for violation ppm',ceil(F(707107,10**6)/base*10**6))
