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
from math import comb
M=110000
scale=F(201,200)
pi=F(314,100)
small=F(22,7)*(scale**2-1)+scale*F(2,100)
assert F(995,1000)-F(201,10000)/pi>F(988,1000)
assert small/(2*F(988,1000))<F(1,20)
assert scale**2*(N-1)+F(1,100)<M-11
assert 1/(2*11*F(99,100))<F(1,20)
L=sum(comb(16,k) for k in range(5))
rho=F(1,20)
gap=1-(N-1)*L*rho**8
assert gap>0
tail=sqrtup(F(comb(16,5))*(scale**2/30000)**5)
past=sqrtup(N*L/gap)*rho**12
mode=tail+past
change=33*(scale-1)+16*(F(1,N)+F(1,M))
drift=cap*F(3,800)*change
print('sites both chains',4*(16*(M-1)+1),'blocks',L)
print('gap lower ppm',int(gap*10**6),'pulse drift upper trillionths',up(drift))
print('local, past upper trillionths',up(tail),up(past))
tv=2*N*cap*mode
res=(F(1,10**11)+area+drift+cap*mode)**2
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
