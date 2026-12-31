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
p=F(35,1000)
q=1-2*p
eps=F(1,1000)
L=92100
P=p
delta=F(1,10000)
dark=F(1,1000000)
def rms(mu):
    return up(mu+mu**2)
U=rms(2*N*delta)
D=rms(3*N*dark)
K=up((2-P)/P**2)+up(eps*(1+2/P)/P)+U
future=up(6/P**2)+U+2*D
var=hmax*(1-2*m)**2+4*m*m*(m-hmax)-(m*m-s*d)**2
assert var>4*m**3
T=700
bad=(1-P)**T+T*P*(1-P)**(T-1)
bad+=(F(3,1)*20/90)**90+(F(3,1)*3/200)**20
T+=90+40
rem=(1+2*up(F(1,L))*up(139*(m*K+D))+139*(m*K+D)/L+F(1,4))/(L-1)
bath=N/s**2*(up((var+3*dark)/L)+(hmax*K+F(87,100)*D)/L+rem)**2
k=5500
n=31700
z=F(24,100)
w=F(92,100)*(1-F(T,k))*(z-z**3/6)
f=2*tail(2*F(5950-k-20)**2/14000)+16*tail(k*w*w/8)
f+=2*tail(2*(F(78100*85,200)-n-20)**2/78100)+4*tail(n*F(6,100)**2/2)
r=F(33,100)
assert r*r/(1-r*r)**3<F(1,4)
assert (1-r*r)*F(106,100)**2>1
pilot=up(8/F(k)/((1-F(T,k))*(1-z*z/6))**2)
phase=F(N,4)*((up(2/(n*(1-z*z)))+2/F(n)+F(106,100)*pilot*future/n)**2+10*f)
lo=lower*(1-F(2064,1988)*eps)**2
total=(bath+phase+250000*bad)/(1-eps)
print('ceilings thousandths bath phase tail total and lower floor',*[int(x*1000)+1 for x in (bath,phase,250000*bad,total)],int(lo*1000))
assert 1-2*F(8,100)+hmax<F(87,100)
assert 790*m+20<=139
assert total<F(365,100)<F(3684,1000)<lo
assert 4*F(1,400000000)==delta**2
