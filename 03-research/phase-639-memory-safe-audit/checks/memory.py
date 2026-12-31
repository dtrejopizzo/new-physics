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
K2=eps*(1+2/p)/p
B2=eps*m*(1+2*m/p)/p
var=hmax*(1-2*m)**2+4*m*m*(m-(m*m-s*d))
assert 1>4*m+2*s*d/F(8,100)
bath=N/s**2*(up(var/L+2*m*m/(L*(L-1)))+2*up(B2)/L)**2
k=5500
n=31700
z=F(25,100)
w=F(92,100)*(1-F(650,k))*(z-z**3/6)
f=2*tail(2*F(5950-k)**2/14000)+16*tail(k*w*w/8)
f+=2*tail(2*(F(78100*85,200)-n)**2/78100)+4*tail(n*F(6,100)**2/2)
f+=(1-p)**650
r=F(33,100)
assert r*r/(1-r*r)**3<F(1,4)
assert (1-r*r)*F(106,100)**2>1
phase=F(N,4)*((up(2/(n*(1-z*z)))+1/F(n)+F(212,100)*up(K2)/n)**2+10*f)
lo=lower*(1-F(2064,1988)*eps)**2
print('thousandths bath phase conditional upper; lower floor',*[int(x*1000)+1 for x in (bath,phase,(bath+phase)/(1-eps))],int(lo*1000))
assert (1+F(7,1000))**N*F(10,11)**7900 < F(1,10**20)
assert (bath+phase)/(1-eps)<F(3464,1000)<F(3684,1000)<lo
