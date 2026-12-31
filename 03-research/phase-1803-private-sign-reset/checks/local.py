from fractions import Fraction as F
from math import isqrt, factorial
def sqrtup(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
def up(x):
    return -(-x*10**12//1)
N=100000
n=N//2
area=F(1,50)
cap=F(8,5)
assert F(15769219953,10**10)+area<cap
jitter=F(1,200)
mode=(16*(F(1,100)+jitter))**8/factorial(8)
tv=2*N*cap*mode
res=(F(1,10**11)+area+cap*mode)**2
bias=F(1,1000)**2/F(499,1000)
shift=(bias+res/2)/20
q=F(1,40)
chi=2*N*shift**2/(q*(1-q))
assert chi<1
sepTV=sqrtup(chi/(1-chi))/2
sep=F(1118088663,10**9)-4*(tv+sepTV)
p=2*shift
c=F(145,1000)
rms=16*sqrtup(p*p+p/n)/c+2*sqrtup(F(2,10**9))
risk=(sqrtup(F(7621357,10**9))+rms)**2+4*tv
for name,z in [('mode',mode),('projection TV',tv),('retention',res),('shift',shift),('pattern TV',sepTV),('joint risk',risk)]:
    print(name,'upper trillionths',up(z))
print('separate risk lower trillionths',-up(-sep))
assert risk<F(1,100) and sep>1
