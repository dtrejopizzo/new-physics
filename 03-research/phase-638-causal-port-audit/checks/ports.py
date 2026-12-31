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
L=93000
p=F(995,1000)
assert 1-F(425,L-1)>p
assert 1>4*m+2*s*d/F(8,100)
var=hmax*(1-2*p*m)**2+4*m*m*(m-p*(m*m-s*d))
bias=hmax*425/L+m*m/(L-1)
bath=N/s**2*(var/L+2*m*m/(L*(L-1))+bias*bias)
k=5500
n=32000
t=1-F(1325,k)
b=F(979,1000)
z=F(1,4)
w=F(92,100)*t*(z-z**3/6)
f=2*tail(2*F(5950-k)**2/14000)+16*tail(k*w*w/8)
f+=2*tail(2*F(33575-n)**2/79000)+4*tail(n*F(6,100)**2/2)
r=F(33,100)
assert (z+F(6,100))/b<r
assert r*r/(1-r*r)**3/b**4<F(1,4)
assert 1-(z/b)**2>F(934,1000)
assert F(1325,n)-(1-b)<F(21,1000)
pilot=4/F(k)/(t*(1-z*z/6))**2
lin=2/(n*b*b*F(934,1000))+4*pilot*F(21,1000)**2/(b*b*F(934,1000))
phase=F(N,4)*((up(lin)+1/F(n))**2+10*f)
def miss(K,S):
    return (1-F(S,N))**K*(1+F(K*S,N-S-K+1))
false=max(miss(426,5000),miss(901,2000))
service=F(999,1000)
upper=(bath+phase+250000*false)/service
lo=lower*(1-F(2064,1988)*(1-service))**2
print('ceilings in thousandths and lower floor',*[int(x*1000)+1 for x in (bath,phase,250000*false,upper)],int(lo*1000))
assert upper<F(3679,1000)<F(3684,1000)<lo
assert F(22,7)**2/4+4*d*d<F(5,2)
