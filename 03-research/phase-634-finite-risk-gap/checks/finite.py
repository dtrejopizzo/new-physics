from fractions import Fraction as F
from math import factorial,isqrt
def tail(z):
    return 1/sum(z**i/factorial(i) for i in range(70))
def up(z):
    return F(1+isqrt(z.numerator*10**20//z.denominator),10**10)
N=100000
a=F(99,100)
s=F(51,400)
d=F(1,25)
m=F(15,100)
g=F(988,1000)
k=F(19,10)
for y in [-d,d]:
    h=m*m+s*y
    assert (g+k*y)**2*s*s*(1/h+2/(m-h)+1/(1-2*m+h))<1
pi=F(22,7)
lower=N*(1+g)**2/(N+4*pi*pi+k*k+(g+k*d)**2*pi*pi/d**2)
hmax=m*m+s*d
hmin=F(148,1000)**2-s*d
var=hmax*(1-2*m*a)**2/a**4+4*m*m*(m-a*a*hmin)/a**2
bias=F(2,1000)**2+F(65,1000)*up(F(1,500000))
bath=N/s**2*(var/95000+bias*bias)
l=F(21,100)
assert 2*F(14,100)**2<a*a*(l-l**3/6)**2
n=32800
f=4*tail(2*F(14000*85//400-2500)**2/14000)+8*tail(2500*F(14,100)**2/2)
f+=2*tail(2*F(81000*85//200-n)**2/81000)+4*tail(n*F(6,100)**2/2)
lin=2/(n*a*a*F(95,100))+(F(46,100)*up(F(1,500000)))**2
phase=F(N,4)*((up(lin)+1/F(n))**2+10*f)
assert lower>F(369,100) and bath<F(178,100) and phase<F(167,100)
assert F(46,100)>2*l/(a*a*F(95,100))
assert F(65,1000)>(F(45,1000)-hmin+hmax)/a**3
assert F(3,10)/(1-F(9,100))**2/a**2<F(2,5)
print('in thousandths: lower floor',int(1000*lower),'bath and phase ceilings',int(1000*bath)+1,int(1000*phase)+1)
